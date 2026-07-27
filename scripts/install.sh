#!/usr/bin/env bash
# Copy this skill (SKILL.md, agents/, references/, scripts/) to the
# configured agent skill directories and verify identical sha256 across
# copies. Real file copies, not symlinks — different agents may resolve
# symlinks or discover skills differently.
#
# Usage:
#   scripts/install.sh              # dry run (default): prints the plan only
#   scripts/install.sh --apply      # actually copies and verifies checksums

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILL_NAME="user-eye"

TARGETS=(
  "$HOME/.claude-personal/skills/$SKILL_NAME"
  "$HOME/.claude-work/skills/$SKILL_NAME"
  "$HOME/everspin/.codex-local/skills/$SKILL_NAME"
  "$HOME/.agents/skills/$SKILL_NAME"
  "$HOME/.claude/skills/$SKILL_NAME"
)

# Files/directories copied into each target. tests/, .venv/, .gitignore,
# requirements-dev.txt, and LICENSE are excluded — they're repo-only.
SOURCES=(
  "SKILL.md"
  "agents"
  "references"
  "scripts/validate_rule_tables.py"
  "scripts/compose_checklist.py"
)

APPLY=0
for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    --dry-run) APPLY=0 ;;
    *)
      echo "unknown argument: $arg" >&2
      exit 2
      ;;
  esac
done

sha256_of_dir() {
  local dir="$1"
  ( cd "$dir" && find . -type f -print0 | sort -z | xargs -0 shasum -a 256 ) \
    | shasum -a 256 | awk '{print $1}'
}

if [[ "$APPLY" -eq 0 ]]; then
  echo "[dry-run] would copy the following into ${#TARGETS[@]} target directories:"
  for src in "${SOURCES[@]}"; do
    echo "  - $src"
  done
  echo "[dry-run] targets:"
  for target in "${TARGETS[@]}"; do
    echo "  - $target"
  done
  echo "[dry-run] no files were copied. Re-run with --apply to install."
  exit 0
fi

for target in "${TARGETS[@]}"; do
  echo "installing to $target"
  rm -rf "$target"
  mkdir -p "$target"
  for src in "${SOURCES[@]}"; do
    src_path="$REPO_ROOT/$src"
    if [[ -d "$src_path" ]]; then
      mkdir -p "$target/$(dirname "$src")"
      cp -R "$src_path" "$target/$src"
    else
      mkdir -p "$target/$(dirname "$src")"
      cp "$src_path" "$target/$src"
    fi
  done
done

echo "verifying identical checksums across all ${#TARGETS[@]} copies..."
reference_hash="$(sha256_of_dir "${TARGETS[0]}")"
mismatch=0
for target in "${TARGETS[@]}"; do
  hash="$(sha256_of_dir "$target")"
  if [[ "$hash" != "$reference_hash" ]]; then
    echo "MISMATCH: $target ($hash) != ${TARGETS[0]} ($reference_hash)" >&2
    mismatch=1
  fi
done

if [[ "$mismatch" -eq 1 ]]; then
  echo "checksum verification failed" >&2
  exit 1
fi

echo "all ${#TARGETS[@]} copies verified identical (sha256: $reference_hash)"
