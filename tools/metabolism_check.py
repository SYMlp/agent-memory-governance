#!/usr/bin/env python3
"""Metabolism check for an agent's working-memory file.

A working memory that only grows turns into a changelog: every session pays
an attention tax reading stale focus entries. This reconciler checks a
markdown working-memory file against a declared density budget and reports
drift — it never edits anything (judgment stays with the human).

Checks:
  1. total line count of the focus section vs budget / alert threshold
  2. per-entry line count vs the entry contract
  3. stale entries (older than --stale-days) -> eviction candidates,
     to be resolved as either "graduate" (promote the content to a
     long-lived home: spec / rules / knowledge base) or "cremate"
     (delete; the changelog already has the full story)

Exit codes (CI-friendly): 0 healthy / 1 over budget / 2 over alert threshold /
3 usage or I/O error (bad arguments, unreadable file, section not found).

Usage:
  python metabolism_check.py path/to/working-memory.md
  python metabolism_check.py wm.md --section "当前焦点" --budget 100 --alert 150
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path

DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def find_section(lines: list[str], section: str) -> tuple[int, int] | None:
    """Return (start, end) line indexes of the H2 section body, excluding header.

    Matches the H2 heading text exactly (after stripping), so a
    "## Current focus archive" section can't shadow "## Current focus".
    """
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and line[3:].strip() == section:
            start = i + 1
            break
    if start is None:
        return None
    end = len(lines)
    for j in range(start, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return start, end


def split_entries(lines: list[str], start: int, end: int) -> list[tuple[int, list[str]]]:
    """Entries are top-level list items ('- ...'); each block runs to the next one."""
    entries: list[tuple[int, list[str]]] = []
    current_start = None
    for i in range(start, end):
        if lines[i].startswith("- "):
            if current_start is not None:
                entries.append((current_start, lines[current_start:i]))
            current_start = i
    if current_start is not None:
        entries.append((current_start, lines[current_start:end]))
    return entries


def entry_date(block: list[str]) -> date | None:
    m = DATE_RE.search(block[0])
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def entry_head(block: list[str], width: int = 60) -> str:
    head = re.sub(r"\*+", "", block[0].lstrip("- ").strip()).strip(" :")
    return head[:width] + ("…" if len(head) > width else "")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", type=Path)
    ap.add_argument("--section", default="Current focus",
                    help='exact H2 heading holding focus entries '
                         '(default: "Current focus"; e.g. --section "当前焦点")')
    ap.add_argument("--budget", type=int, default=100, help="section line budget")
    ap.add_argument("--alert", type=int, default=150, help="drift alert threshold")
    ap.add_argument("--entry-max", type=int, default=15, help="max lines per entry")
    ap.add_argument("--stale-days", type=int, default=30,
                    help="entries older than this become eviction candidates")
    ap.add_argument("--today", default=None,
                    help="override today's date (YYYY-MM-DD), for reproducible runs")
    args = ap.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"error: cannot read {args.file}: {e}", file=sys.stderr)
        return 3
    lines = text.split("\n")

    loc = find_section(lines, args.section)
    if loc is None:
        print(f"error: no H2 section titled {args.section!r} in {args.file}",
              file=sys.stderr)
        return 3
    start, end = loc

    # trim leading/trailing blanks for a fair count
    body = lines[start:end]
    while body and not body[0].strip():
        body = body[1:]
        start += 1
    while body and not body[-1].strip():
        body = body[:-1]
        end -= 1
    total = len(body)

    try:
        today = (datetime.strptime(args.today, "%Y-%m-%d").date()
                 if args.today else date.today())
    except ValueError:
        print(f"error: --today expects YYYY-MM-DD, got {args.today!r}",
              file=sys.stderr)
        return 3
    entries = split_entries(lines, start, end)

    print(f"working-memory metabolism report — {args.file}")
    print(f"section: {args.section} (lines {start + 1}-{end}, {total} lines)")

    status = "OK"
    exit_code = 0
    if total > args.alert:
        status, exit_code = "DRIFT (over alert)", 2
    elif total > args.budget:
        status, exit_code = "WARN (over budget)", 1
    print(f"budget: {args.budget} / alert: {args.alert} -> {status}")
    print(f"entries: {len(entries)} (per-entry max {args.entry_max} lines)\n")

    oversized: list[str] = []
    stale: list[str] = []
    print(f"{'#':>3} {'lines':>5} {'date':<12} head")
    for n, (_, block) in enumerate(entries, 1):
        d = entry_date(block)
        n_lines = len([l for l in block if l.strip()])
        marks = []
        if n_lines > args.entry_max:
            marks.append("oversize")
            oversized.append(entry_head(block))
        if d and (today - d).days > args.stale_days:
            marks.append(f"stale {((today - d).days)}d")
            stale.append(entry_head(block))
        mark = f"  <- {', '.join(marks)}" if marks else ""
        print(f"{n:>3} {n_lines:>5} {str(d or '?'):<12} {entry_head(block)}{mark}")

    if oversized or stale:
        print("\neviction menu candidates (resolve each as GRADUATE or CREMATE):")
        for h in dict.fromkeys(oversized + stale):
            print(f"  [ ] {h}")
        print("\n  GRADUATE = promote content to a long-lived home (spec / rules / KB)")
        print("  CREMATE  = delete the entry; the changelog already holds the story")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
