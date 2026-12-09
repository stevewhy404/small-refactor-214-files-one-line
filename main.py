#!/usr/bin/env python3
"""Write one commit-message line to /output/entry.txt.

The entry is the funniest one-line commit message an AI agent could
write after its 'small refactor' quietly touched 214 files.
"""
import os

LINE = "small refactor: touched 214 files, changed nothing, one reviewer quietly updating their resume"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
