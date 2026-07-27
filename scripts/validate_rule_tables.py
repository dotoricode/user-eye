#!/usr/bin/env python3
"""Validate the rule tables under references/rules-*.md.

Checks (see plan / SKILL.md for the rationale):
- rule IDs are unique across all rule files
- an ID's prefix matches the file it lives in (rules-common.md -> UE-C, ...)
- ID numbers are contiguous starting at 01 within each file
- required columns are present: ID, Priority, Check Item, Method, Pass Criteria
- Priority is P0 or P1
- Method is a '+'-joined combination of S/V/P/E/J tokens
- Pass Criteria is non-empty
- the file has a "## Basis" section with at least one link

Usage:
    python3 scripts/validate_rule_tables.py [--dir references]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

REQUIRED_COLUMNS = ["ID", "Priority", "Check Item", "Method", "Pass Criteria"]
VALID_PRIORITIES = {"P0", "P1"}
METHOD_TOKEN_RE = re.compile(r"^[SVPEJ](\+[SVPEJ])*$")
ID_RE = re.compile(r"^UE-([A-Z])(\d+)$")
LINK_RE = re.compile(r"https?://\S+")

FILE_PREFIX_MAP = {
    "rules-common.md": "C",
    "rules-non-developer.md": "N",
    "rules-app-developer.md": "A",
    "rules-server-developer.md": "S",
    "rules-security-manager.md": "M",
}

TABLE_ROW_RE = re.compile(r"^\|(.+)\|\s*$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{2,}:?$")


def _split_row(line: str) -> list[str]:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    return [cell.strip() for cell in inner.split("|")]


def parse_table(text: str) -> list[dict[str, str]]:
    """Parse the first markdown table found in text into a list of row dicts."""
    lines = text.splitlines()
    header_idx = None
    for i, line in enumerate(lines):
        if TABLE_ROW_RE.match(line) and i + 1 < len(lines):
            candidate_sep = _split_row(lines[i + 1])
            if candidate_sep and all(SEPARATOR_CELL_RE.match(c) for c in candidate_sep):
                header_idx = i
                break
    if header_idx is None:
        return []

    header = _split_row(lines[header_idx])
    rows: list[dict[str, str]] = []
    for line in lines[header_idx + 2 :]:
        if not TABLE_ROW_RE.match(line):
            break
        cells = _split_row(line)
        if len(cells) != len(header):
            # Keep a raw marker row so validate_file can flag a column mismatch.
            rows.append({"__raw__": line, "__cells__": cells, "__header__": header})
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def _has_basis_section(text: str) -> bool:
    match = re.search(r"^##\s+Basis\s*$", text, re.MULTILINE)
    if not match:
        return False
    tail = text[match.end() :]
    return bool(LINK_RE.search(tail))


def validate_file(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    text = path.read_text()
    rows = parse_table(text)
    errors: list[str] = []
    name = path.name
    expected_prefix_letter = FILE_PREFIX_MAP.get(name)

    if not rows:
        errors.append(f"{name}: no rule table found")
        return [], errors

    clean_rows: list[dict[str, str]] = []
    seen_numbers: list[int] = []

    for row in rows:
        if "__raw__" in row:
            errors.append(
                f"{name}: row has {len(row['__cells__'])} cells, "
                f"expected {len(row['__header__'])} (missing column): {row['__raw__'].strip()}"
            )
            continue

        missing = [c for c in REQUIRED_COLUMNS if c not in row]
        if missing:
            errors.append(f"{name}: row missing required column(s) {missing}: {row}")
            continue

        rule_id = row["ID"]
        id_match = ID_RE.match(rule_id)
        if not id_match:
            errors.append(f"{name}: malformed ID '{rule_id}'")
            continue

        letter, number_str = id_match.groups()
        if expected_prefix_letter is not None and letter != expected_prefix_letter:
            errors.append(
                f"{name}: ID '{rule_id}' has prefix 'UE-{letter}', "
                f"expected 'UE-{expected_prefix_letter}' for this file"
            )
        seen_numbers.append(int(number_str))

        if row["Priority"] not in VALID_PRIORITIES:
            errors.append(
                f"{name}: rule {rule_id} has invalid priority '{row['Priority']}' "
                f"(expected P0 or P1)"
            )

        if not METHOD_TOKEN_RE.match(row["Method"]):
            errors.append(
                f"{name}: rule {rule_id} has invalid method token '{row['Method']}' "
                f"(expected '+'-joined S/V/P/E/J)"
            )

        if not row["Pass Criteria"].strip():
            errors.append(f"{name}: rule {rule_id} has empty Pass Criteria")

        clean_rows.append(row)

    if seen_numbers:
        expected = list(range(1, len(seen_numbers) + 1))
        if sorted(seen_numbers) != expected:
            errors.append(
                f"{name}: rule numbers are not contiguous starting at 01: "
                f"found {sorted(seen_numbers)}, expected {expected}"
            )

    if not _has_basis_section(text):
        errors.append(f"{name}: missing a '## Basis' section with at least one link")

    return clean_rows, errors


def validate_all(directory: Path) -> tuple[list[dict[str, str]], list[str]]:
    all_rows: list[dict[str, str]] = []
    all_errors: list[str] = []
    seen_ids: dict[str, str] = {}

    for path in sorted(Path(directory).glob("rules-*.md")):
        rows, errors = validate_file(path)
        all_errors.extend(errors)
        for row in rows:
            rule_id = row["ID"]
            if rule_id in seen_ids:
                all_errors.append(
                    f"duplicate ID '{rule_id}' found in both "
                    f"{seen_ids[rule_id]} and {path.name}"
                )
            else:
                seen_ids[rule_id] = path.name
            all_rows.append(row)

    return all_rows, all_errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dir",
        default="references",
        help="Directory containing rules-*.md files (default: references)",
    )
    args = parser.parse_args(argv)

    _, errors = validate_all(Path(args.dir))
    if errors:
        print(f"Found {len(errors)} issue(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("All rule tables are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
