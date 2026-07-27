#!/usr/bin/env python3
"""Compose a combined checklist from common + role-specific rule tables.

Usage:
    python3 scripts/compose_checklist.py --audience server-developer --artifact api-spec
    python3 scripts/compose_checklist.py --audience non-developer --audience security-manager \\
        --artifact web-ui
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_rule_tables as vrt  # noqa: E402

AUDIENCE_FILES = {
    "non-developer": "rules-non-developer.md",
    "app-developer": "rules-app-developer.md",
    "server-developer": "rules-server-developer.md",
    "security-manager": "rules-security-manager.md",
}

COMMON_FILE = "rules-common.md"

# Mirrors references/artifact-routing.md. Keep these two in sync when the
# routing table changes.
ARTIFACT_PLAYWRIGHT = {
    "markdown": "not used",
    "static-html": "conditional",
    "screenshot": "not used",
    "web-ui": "used",
    "admin-console": "used",
    "app-sdk": "not used",
    "api-spec": "usually not used",
    "native-app": "not used (use app-specific tools)",
}


def playwright_status(artifact: str) -> str:
    if artifact not in ARTIFACT_PLAYWRIGHT:
        raise ValueError(
            f"unknown artifact type '{artifact}', expected one of {sorted(ARTIFACT_PLAYWRIGHT)}"
        )
    return ARTIFACT_PLAYWRIGHT[artifact]


def build_checklist(
    audiences: list[str], artifact: str, references_dir: Path
) -> list[dict[str, str]]:
    for audience in audiences:
        if audience not in AUDIENCE_FILES:
            raise ValueError(
                f"unknown audience '{audience}', expected one of {sorted(AUDIENCE_FILES)}"
            )
    if artifact not in ARTIFACT_PLAYWRIGHT:
        raise ValueError(
            f"unknown artifact type '{artifact}', expected one of {sorted(ARTIFACT_PLAYWRIGHT)}"
        )

    references_dir = Path(references_dir)
    rows: list[dict[str, str]] = []

    common_rows, common_errors = vrt.validate_file(references_dir / COMMON_FILE)
    if common_errors:
        raise ValueError(f"rules-common.md failed validation: {common_errors}")
    rows.extend(common_rows)

    for audience in audiences:
        role_rows, role_errors = vrt.validate_file(references_dir / AUDIENCE_FILES[audience])
        if role_errors:
            raise ValueError(f"{AUDIENCE_FILES[audience]} failed validation: {role_errors}")
        rows.extend(role_rows)

    return rows


def render_checklist(rows: list[dict[str, str]], audiences: list[str], artifact: str) -> str:
    lines = []
    lines.append(f"# User Eye Checklist — {', '.join(audiences)} / {artifact}")
    lines.append("")
    lines.append(f"Playwright MCP: {playwright_status(artifact)}")
    lines.append("")
    lines.append("| ID | Priority | Check Item | Method | Pass Criteria | 판정 | 증거등급 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for row in rows:
        lines.append(
            f"| {row['ID']} | {row['Priority']} | {row['Check Item']} | "
            f"{row['Method']} | {row['Pass Criteria']} |  |  |"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--audience",
        action="append",
        required=True,
        choices=sorted(AUDIENCE_FILES),
        help="User role to include (repeatable)",
    )
    parser.add_argument(
        "--artifact",
        required=True,
        choices=sorted(ARTIFACT_PLAYWRIGHT),
        help="Artifact type under review",
    )
    parser.add_argument(
        "--references-dir",
        default="references",
        help="Directory containing rules-*.md files (default: references)",
    )
    args = parser.parse_args(argv)

    try:
        rows = build_checklist(args.audience, args.artifact, Path(args.references_dir))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(render_checklist(rows, args.audience, args.artifact))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
