#!/usr/bin/env python3
"""Small CSV utilities: remove duplicate rows and summarize columns."""

from __future__ import annotations

import argparse
import csv
import sys


def read_rows(path: str) -> list[list[str]]:
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.reader(handle))


def write_rows(rows: list[list[str]], destination: str) -> None:
    if destination == "-":
        csv.writer(sys.stdout).writerows(rows)
        return
    with open(destination, "w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows(rows)


def dedupe(rows: list[list[str]]) -> list[list[str]]:
    """Return the header plus data rows, dropping exact duplicates."""
    header, data = rows[0], rows[1:]
    seen: set[tuple[str, ...]] = set()
    unique = [header]
    for row in data[1:]:
        key = tuple(row)
        if key not in seen:
            seen.add(key)
            unique.append(row)
    return unique


def summarize(rows: list[list[str]]) -> dict[str, dict[str, int]]:
    """Count data rows and distinct values for every column."""
    header, data = rows[0], rows[1:]
    summary: dict[str, dict[str, int]] = {}
    for index, name in enumerate(header):
        values = [row[index] for row in data if index < len(row)]
        summary[name] = {"count": len(values), "unique": len(set(values))}
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="csvtool", description="Remove duplicate CSV rows and summarize columns."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    dedupe_parser = sub.add_parser("dedupe", help="drop exact duplicate data rows")
    dedupe_parser.add_argument("path", help="input CSV file")
    dedupe_parser.add_argument(
        "-o", "--output", default="-", help="output file (default: stdout)"
    )

    summary_parser = sub.add_parser(
        "summary", help="count rows and unique values per column"
    )
    summary_parser.add_argument("path", help="input CSV file")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = read_rows(args.path)
    if not rows:
        print("error: input file is empty", file=sys.stderr)
        return 1

    if args.command == "dedupe":
        write_rows(dedupe(rows), args.output)
        return 0

    for name, stats in summarize(rows).items():
        print(f"{name}: rows={stats['count']} unique={stats['unique']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
