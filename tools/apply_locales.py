#!/usr/bin/env python3
"""Apply the reviewed source overlay to Starling v0.9.3 (not an APK patcher)."""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from check_locale import ROOT, load, issues, placeholders
import apply_launcher

PIN = "e8f7d1528fd3384287110e52b62f770e0bae0df6"
GAME = "crates/sunrise-client/assets/sunrise/lang"
PLATFORM = "crates/starling-platform/assets/lang"
ANDROID = "packaging/android"
JAVA = ANDROID + "/java/io/github/juanluci/starling"

def strings(text, where):
    root = ET.fromstring(text)
    if root.tag != "resources":
        raise ValueError(f"{where}: invalid resource root")
    values = {}
    for node in root:
        name = node.attrib.get("name")
        if node.tag != "string" or not name or name in values or list(node):
            raise ValueError(f"{where}: invalid/duplicate string: {name}")
        values[name] = node.text or ""
    return values

def plan(source):
    updates = {}
    for target, resource in ((GAME, "game"), (PLATFORM, "android")):
        local = ROOT / "locales" / resource
        en = load(local / "en_us.json")
        if en != load(source / target / "en_us.json"):
            raise ValueError(f"{target}: upstream English does not match pinned {PIN}")
        zh = load(local / "zh_cn.json")
        if any(issues(en, zh).values()):
            raise ValueError(f"{local}: locale check failed")
        updates[source / target / "zh_cn.json"] = (local / "zh_cn.json").read_text(encoding="utf-8")
    if set(load(ROOT / "locales/game/en_us.json")) & set(load(ROOT / "locales/android/en_us.json")):
        raise ValueError("duplicate keys between game and Starling platform")
    res = source / ANDROID / "res"
    default = (ROOT / "locales/android/res/values/locale_extra.xml").read_text(encoding="utf-8")
    chinese = (ROOT / "locales/android/res/values-zh-rCN/locale_zh_cn.xml").read_text(encoding="utf-8")
    ref = {}
    for file in ("diagnostics.xml", "folders.xml"):
        parsed = strings((res / "values" / file).read_text(encoding="utf-8"), file)
        if set(ref) & set(parsed):
            raise ValueError("duplicate upstream Android resource")
        ref.update(parsed)
    extra = strings(default, "locale_extra.xml")
    if set(ref) & set(extra):
        raise ValueError("new resource duplicates upstream resource")
    ref.update(extra)
    zh = strings(chinese, "locale_zh_cn.xml")
    if ref.keys() != zh.keys() or any(placeholders(ref[k]) != placeholders(zh[k]) for k in ref):
        raise ValueError("Android string keys or placeholders do not match")
    updates[res / "values/locale_extra.xml"] = default
    updates[res / "values-zh-rCN/locale_zh_cn.xml"] = chinese
    patches = json.loads((ROOT / "patches/android-java.json").read_text(encoding="utf-8"))
    for name, replacements in patches.items():
        if Path(name).name != name or not name.endswith(".java"):
            raise ValueError(f"invalid Java path: {name}")
        path = source / JAVA / name
        code = path.read_text(encoding="utf-8")
        for old, new in replacements:
            # Exact-match and fail closed on an upstream change.
            if code.count(old) == 1:
                code = code.replace(old, new, 1)
            elif code.count(old) == 0 and code.count(new) == 1:
                continue
            else:
                raise ValueError(f"{name}: replacement did not match exactly once: {old[:70]}")
        updates[path] = code
    updates.update(apply_launcher.plan(source))
    return updates

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="upstream source checkout")
    parser.add_argument("--check", action="store_true", help="validate without writing")
    args = parser.parse_args()
    try:
        updates = plan(args.source.resolve())
        if not args.check:
            for path, text in updates.items():
                path.parent.mkdir(parents=True, exist_ok=True)
                if isinstance(text, bytes):
                    path.write_bytes(text)
                else:
                    path.write_text(text, encoding="utf-8")
        print(f"OK: {len(updates)} files {'validated' if args.check else 'applied'}")
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
