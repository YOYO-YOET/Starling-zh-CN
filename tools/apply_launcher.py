#!/usr/bin/env python3
"""Apply the fixed v0.9.3 Android launcher translations and CJK font."""
import hashlib
import json
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
# Our checked literals are exact Rust strings; do not replace substrings in IDs or file paths.
LITERAL = re.compile(r'"(?:[^"\\\n]|\\.)*"')
FORMAT = re.compile(r"\{[^{}]*\}")

def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def plan(source):
    changes = {}
    locales = load_json(ROOT / "patches/launcher-rust-zh-cn.json")
    structural = load_json(ROOT / "patches/rust-font-and-defaults.json")
    fingerprints = load_json(ROOT / "patches/rust-fingerprints.json")
    for rel, dictionary in locales.items():
        path = source / rel
        code = path.read_text(encoding="utf-8")
        orig = hashlib.sha256(code.encode()).hexdigest()
        hashes = fingerprints[rel]
        if orig == hashes["after"]:
            changes[path] = code
            continue
        if orig != hashes["before"]:
            raise ValueError(f"{rel}: source does not match Starling v0.9.3; refusing to patch")
        counts = dict.fromkeys(dictionary, 0)
        for en, zh in dictionary.items():
            if FORMAT.findall(en) != FORMAT.findall(zh):
                raise ValueError(f"{rel}: format arguments changed: {en}")
        def translate(match):
            key = match[0][1:-1]
            if key not in dictionary:
                return match[0]
            counts[key] += 1
            return json.dumps(dictionary[key], ensure_ascii=False)
        updated = LITERAL.sub(translate, code)
        missing = [key for key, count in counts.items() if not count]
        if missing:
            raise ValueError(f"{rel}: missing Rust literals: {missing}")
        if hashlib.sha256(updated.encode()).hexdigest() != hashes["after"]:
            raise ValueError(f"{rel}: generated patch fingerprint differs")
        changes[path] = updated
    for rel, pairs in structural.items():
        path = source / rel
        code = path.read_text(encoding="utf-8")
        orig = hashlib.sha256(code.encode()).hexdigest()
        hashes = fingerprints[rel]
        if orig == hashes["after"]:
            changes[path] = code
            continue
        if orig != hashes["before"]:
            raise ValueError(f"{rel}: source does not match pinned v0.9.3")
        for old, new in pairs:
            if code.count(old) != 1:
                raise ValueError(f"{rel}: patch did not match exactly once")
            code = code.replace(old, new, 1)
        if hashlib.sha256(code.encode()).hexdigest() != hashes["after"]:
            raise ValueError(f"{rel}: generated structural patch fingerprint differs")
        changes[path] = code
    font = (ROOT / "fonts/starling_zh_cn_ui.otf").read_bytes()
    if hashlib.sha256(font).hexdigest() != "d52d474a70e2c0fc5f5da0fa212b0c35303d8221b56fd691f29d9c7aa5307a83":
        raise ValueError("CJK font SHA-256 differs")
    changes[source / "crates/sunrise-client/assets/starling_zh_cn_ui.otf"] = font
    changes[source / "crates/sunrise-client/assets/starling_zh_cn_ui.OFL.txt"] = (ROOT / "fonts/OFL.txt").read_text(encoding="utf-8")
    return changes
