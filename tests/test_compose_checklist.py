"""Tests for scripts/compose_checklist.py."""

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import compose_checklist as cc  # noqa: E402

REFERENCES = REPO_ROOT / "references"


def test_single_audience_combines_common_and_role_rules():
    # Arrange / Act
    rows = cc.build_checklist(["non-developer"], "markdown", references_dir=REFERENCES)

    # Assert: 14 common + 8 non-developer
    assert len(rows) == 22
    ids = {row["ID"] for row in rows}
    assert "UE-C01" in ids
    assert "UE-N01" in ids
    assert not any(i.startswith("UE-A") for i in ids)


def test_multiple_audiences_combine_without_duplicating_common_rules():
    # Arrange / Act
    rows = cc.build_checklist(
        ["non-developer", "security-manager"], "web-ui", references_dir=REFERENCES
    )

    # Assert: 14 common + 8 non-developer + 14 security-manager, common only once
    assert len(rows) == 14 + 8 + 14
    common_ids = [row["ID"] for row in rows if row["ID"].startswith("UE-C")]
    assert len(common_ids) == 14


def test_unknown_audience_raises_value_error():
    # Arrange / Act / Assert
    with pytest.raises(ValueError):
        cc.build_checklist(["astronaut"], "markdown", references_dir=REFERENCES)


def test_unknown_artifact_raises_value_error():
    # Arrange / Act / Assert
    with pytest.raises(ValueError):
        cc.build_checklist(["non-developer"], "spaceship-console", references_dir=REFERENCES)


@pytest.mark.parametrize(
    "artifact,expected",
    [
        ("markdown", "not used"),
        ("web-ui", "used"),
        ("static-html", "conditional"),
    ],
)
def test_playwright_status_matches_artifact_routing(artifact, expected):
    # Arrange / Act
    status = cc.playwright_status(artifact)

    # Assert
    assert status == expected


def test_render_checklist_includes_playwright_header_and_empty_judgment_column():
    # Arrange
    rows = cc.build_checklist(["app-developer"], "app-sdk", references_dir=REFERENCES)

    # Act
    output = cc.render_checklist(rows, ["app-developer"], "app-sdk")

    # Assert
    assert "Playwright" in output
    assert "not used" in output
    assert "| UE-A01 |" in output
    # Judgment column present but left blank for the reviewer to fill in
    assert "판정" in output or "Judgment" in output


def test_main_writes_output_to_stdout(capsys):
    # Arrange / Act
    exit_code = cc.main(
        [
            "--audience",
            "server-developer",
            "--artifact",
            "api-spec",
            "--references-dir",
            str(REFERENCES),
        ]
    )

    # Assert
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "UE-S01" in captured.out
