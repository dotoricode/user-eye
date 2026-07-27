"""Tests for scripts/validate_rule_tables.py.

Arrange-Act-Assert throughout. Fixtures under tests/fixtures/rules/<case>/
each contain exactly one rules-*.md file isolating a single violation,
so validate_all() run against that directory should report exactly the
issue the case name describes.
"""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_rule_tables as vrt  # noqa: E402

FIXTURES = REPO_ROOT / "tests" / "fixtures" / "rules"
REFERENCES = REPO_ROOT / "references"


def test_parse_table_extracts_rows_with_expected_columns():
    # Arrange
    text = (FIXTURES / "valid" / "rules-common.md").read_text()

    # Act
    rows = vrt.parse_table(text)

    # Assert
    assert len(rows) == 2
    assert rows[0]["ID"] == "UE-C01"
    assert rows[0]["Priority"] == "P0"
    assert rows[0]["Method"] == "S+J"
    assert rows[0]["Pass Criteria"] == "Something is confirmed"


def test_validate_all_on_real_references_dir_has_no_errors():
    # Arrange / Act
    _, errors = vrt.validate_all(REFERENCES)

    # Assert
    assert errors == [], f"production rule tables have violations: {errors}"


def test_validate_all_on_real_references_dir_has_60_unique_ids():
    # Arrange / Act
    rows, errors = vrt.validate_all(REFERENCES)

    # Assert
    assert errors == []
    ids = [row["ID"] for row in rows]
    assert len(ids) == 60
    assert len(set(ids)) == 60


def test_duplicate_id_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "duplicate_id")

    # Assert
    assert any("duplicate" in e.lower() for e in errors)


def test_bad_prefix_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "bad_prefix")

    # Assert
    assert any("prefix" in e.lower() for e in errors)


def test_noncontiguous_numbering_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "noncontiguous")

    # Assert
    assert any("contiguous" in e.lower() for e in errors)


def test_bad_priority_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "bad_priority")

    # Assert
    assert any("priority" in e.lower() for e in errors)


def test_bad_method_token_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "bad_method")

    # Assert
    assert any("method" in e.lower() for e in errors)


def test_missing_column_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "missing_column")

    # Assert
    assert any("column" in e.lower() for e in errors)


def test_empty_pass_criteria_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "empty_criteria")

    # Assert
    assert any("pass criteria" in e.lower() for e in errors)


def test_missing_basis_section_is_reported():
    # Arrange / Act
    _, errors = vrt.validate_all(FIXTURES / "missing_basis")

    # Assert
    assert any("basis" in e.lower() for e in errors)


def test_main_returns_zero_on_valid_dir():
    # Arrange / Act
    exit_code = vrt.main(["--dir", str(FIXTURES / "valid")])

    # Assert
    assert exit_code == 0


def test_main_returns_nonzero_on_invalid_dir():
    # Arrange / Act
    exit_code = vrt.main(["--dir", str(FIXTURES / "duplicate_id")])

    # Assert
    assert exit_code == 1
