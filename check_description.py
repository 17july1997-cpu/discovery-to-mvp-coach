#!/usr/bin/env python3
"""
check_description.py

Validate a SKILL.md frontmatter description against the 1024-character hard limit.
Run this before shipping any edit to the description field.

Usage:
    python3 check_description.py path/to/SKILL.md
    python3 check_description.py            # defaults to ./SKILL.md
"""

import sys
import yaml

LIMIT = 1024


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "SKILL.md"

    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"ERROR: file not found: {path}")
        return 2

    parts = content.split("---")
    if len(parts) < 3:
        print("ERROR: could not find a YAML frontmatter block delimited by ---")
        return 2

    try:
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError as e:
        print(f"ERROR: frontmatter is not valid YAML: {e}")
        return 2

    name = data.get("name", "")
    desc = data.get("description", "")

    if not desc:
        print("ERROR: no description field found in frontmatter")
        return 2

    # YAML folded scalars collapse newlines to single spaces; measure the
    # collapsed string, which is what the loader actually sees.
    length = len(desc)
    print(f"skill name        : {name}")
    print(f"description chars : {length}")
    print(f"limit             : {LIMIT}")
    print(f"headroom          : {LIMIT - length}")

    if length > LIMIT:
        print(f"FAIL: description is {length - LIMIT} characters over the limit.")
        return 1

    print("PASS: description is within the limit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
