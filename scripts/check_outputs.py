#!/usr/bin/env python3
"""Check agent outputs for tests/cases.json.

Usage: python3 scripts/check_outputs.py tests/cases.json OUTPUTS.json

OUTPUTS.json maps each case id to the edited text the agent returned (the final
text only, without notes). The script checks that every `must_keep` string is
still present and that no `must_not_contain` string survived. It is a first
pass: a human must still read each output for meaning, register, and new claims.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    cases = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    outputs = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    failed = 0
    for case in cases:
        text = outputs.get(case["id"])
        if text is None:
            print(f"SKIP  {case['id']}: no output")
            continue
        problems = [f"lost {s!r}" for s in case["must_keep"] if s not in text]
        problems += [f"kept {s!r}" for s in case["must_not_contain"] if s in text]
        if problems:
            failed += 1
            print(f"FAIL  {case['id']} ({case['language']}): " + "; ".join(problems))
        else:
            print(f"PASS  {case['id']} ({case['language']})")
    print(f"\n{failed} failed of {sum(1 for c in cases if c['id'] in outputs)} checked")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
