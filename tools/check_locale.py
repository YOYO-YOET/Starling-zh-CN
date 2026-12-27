#!/usr/bin/env python3
"""Check locale keys, duplicate JSON keys, string types and placeholders."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETS = (
    ("游戏本体", "game/en_us.json", "game/zh_cn.json"),
    ("Android 专用", "android/en_us.json", "android/zh_cn.json"),
    ("桌面启动器（历史基准）", "launcher/en.json", "launcher/zh.json"),
)
TOKEN = re.compile(r"%%|%(?:\d+\$)?[a-zA-Z]|\{[A-Za-z_][A-Za-z0-9_]*\}")
def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result

def load(path):
    with Path(path).open(encoding="utf-8") as f:
        data = json.load(f, object_pairs_hook=unique_pairs)
    if not isinstance(data, dict) or not all(isinstance(v, str) for v in data.values()):
        raise ValueError(f"expected a flat string map: {path}")
    return data

def placeholders(value):
    # Unnumbered printf arguments depend on order. Numbered printf and named
    # braces can be moved in the sentence, so compare them as multisets.
    tokens = TOKEN.findall(value)
    positional = [t for t in tokens if t.startswith("%") and t != "%%" and "$" not in t]
    named = sorted(t for t in tokens if t not in positional)
    return positional, named

def issues(en, zh):
    return {
        "缺失键": sorted(en.keys() - zh.keys()),
        "多余键": sorted(zh.keys() - en.keys()),
        "空译文": [k for k in en.keys() & zh.keys() if en[k].strip() and not zh[k].strip()],
        "占位符不一致": [k for k in en.keys() & zh.keys() if placeholders(en[k]) != placeholders(zh[k])],
    }

def main():
    failed = False
    for label, en_file, zh_file in SETS:
        try:
            en, zh = (load(ROOT / "locales" / p) for p in (en_file, zh_file))
            result = issues(en, zh)
        except (OSError, ValueError) as exc:
            print(f"[错误] {label}: {exc}", file=sys.stderr)
            failed = True
            continue
        print(f"{label}: {len(zh)}/{len(en)}")
        for name, keys in result.items():
            print(f"  {name}: {len(keys)}")
            if keys:
                failed = True
                print("  ", keys[:30])
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
