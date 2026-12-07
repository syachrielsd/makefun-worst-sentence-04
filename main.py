"""Worst Sentence in a Code Review — entrypoint.

Reads the tournament-winning line from entry_line.txt (kept beside this
file) and copies it to /output/entry.txt, after self-checking the gate:
UTF-8 text, 1-280 characters, a single non-whitespace line.

Standard library only. Never renders inside the grader sandbox: the line
is committed, this program only copies it.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry_line.txt"
    raw = src.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("gate FAIL: entry_line.txt is not valid UTF-8", file=sys.stderr)
        return 1
    # The committed file holds exactly the line plus at most one trailing
    # newline. Anything else (trailing spaces, blank lines) means the
    # committed line is not the line we think it is, so refuse loudly
    # instead of silently normalising it away.
    if text.endswith("\r\n"):
        line, newline = text[:-2], "\r\n"
    elif text.endswith("\n"):
        line, newline = text[:-1], "\n"
    else:
        line, newline = text, ""
    if line != line.strip():
        print("gate FAIL: entry has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if not line:
        print("gate FAIL: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate FAIL: entry is not a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 280:
        print(f"gate FAIL: entry is {len(line)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw if not newline else line.encode("utf-8"))
    # Verify the round trip: what we wrote must be byte-identical to the
    # committed line, so a sandbox quirk can never silently change the entry.
    if out_path.read_bytes() != line.encode("utf-8"):
        print("FAIL: written output differs from the committed line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {out_path} (verified byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
