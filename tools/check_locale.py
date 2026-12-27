#!/usr/bin/env python3
"""Validate Starling zh-CN locale files against the upstream English references."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETS = [
    ("游戏本体", ROOT / "locales/game/zh_cn.json", ROOT / "locales/game/en_us.json"),
    ("启动器", ROOT / "locales/launcher/zh.json", ROOT / "locales/launcher/en.json"),
]
BRACE = re.compile(r"\{[A-Za-z_][A-Za-z0-9_]*\}")
PRINTF = re.compile(r"%(?:\d+\$)?[a-zA-Z]")


def placeholders(value):
    return sorted(BRACE.findall(value) + PRINTF.findall(value))


def load(path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def main():
    failed = False
    for label, zh_path, en_path in SETS:
        try:
            zh, en = load(zh_path), load(en_path)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[错误] {label}: {exc}")
            failed = True
            continue
        missing = sorted(set(en) - set(zh))
        extra = sorted(set(zh) - set(en))
        mismatch = [
            key for key in set(zh) & set(en)
            if isinstance(zh[key], str) and isinstance(en[key], str)
            and placeholders(zh[key]) != placeholders(en[key])
        ]
        print(f"\n[{label}] 中文 {len(zh)} / 英文 {len(en)}")
        print(f"缺失键：{len(missing)}；多余键：{len(extra)}；占位符不一致：{len(mismatch)}")
        for title, keys in (("缺失", missing), ("多余", extra), ("占位符不一致", mismatch)):
            for key in keys[:30]:
                print(f"  {title}: {key}")
            if len(keys) > 30:
                print(f"  ……另有 {len(keys) - 30} 项")
        if missing or extra or mismatch:
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
