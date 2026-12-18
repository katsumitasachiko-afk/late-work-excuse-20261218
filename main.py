#!/usr/bin/env python3
"""Generates ShiftSlide App Store description entry for late-work excuse bounty."""
import os
import re
from pathlib import Path

ENTRY = "ShiftSlide writes your late note in 3 seconds, picks a ready excuse, texts your boss before you park. Download—your 8am self will thank you later.\n"

def self_check(entry: str) -> None:
    length = len(entry)
    assert 145 <= length <= 157, f"Length {length} not in 145-157"
    digit_groups = re.findall(r'\d+', entry)
    assert len(digit_groups) <= 2, f"Digit groups {digit_groups} exceeds 2"
    assert entry.endswith('\n'), "Missing trailing newline"

def main() -> None:
    self_check(ENTRY)
    script_dir = Path(__file__).resolve().parent
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dir = Path(env_dir)
        if not output_dir.is_absolute():
            output_dir = script_dir / output_dir
    else:
        output_dir = Path("/output")
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            test_file = output_dir / ".write_test"
            test_file.touch()
            test_file.unlink()
        except (OSError, PermissionError):
            output_dir = script_dir / "out"
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY)
    entry_path.chmod(0o644)

if __name__ == "__main__":
    main()