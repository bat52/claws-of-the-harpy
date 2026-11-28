#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Marco Merlin
# Part of the Claws of the Harpy tooling; see LICENSE-CODE.
#
# proofread.sh — non-destructive Markdown proofreading pipeline
#
# SETUP
#   1. Install at least one checker:
#        Vale:         https://vale.sh/docs/vale-cli/installation/
#        Harper CLI:   cargo install harper-cli --locked
#        LanguageTool: ./install-proofreading-tools.sh --lt-only
#                      (or install manually and set LT_JAR=/path/to/languagetool-commandline.jar)
#
#   2. Install Vale's Microsoft style package (optional but recommended):
#        vale sync
#      Run this from the manuscript repository after creating .vale.ini.
#
#   3. Save this script in the manuscript repository and make it executable:
#        chmod +x proofread.sh
#
#   4. Run:
#        ./proofread.sh                 # all book Markdown files
#        ./proofread.sh book/01_ouroboros.md   # selected files
#        ./proofread.sh --changed       # book files changed or untracked vs HEAD
#        ./proofread.sh --all           # all book Markdown files
#
# CONFIGURATION
#   LT_JAR=/path/to/languagetool-commandline.jar
#   LT_LANGUAGE=en-US                  # or en-GB, en, etc.
#   PROOFREAD_REPORT_DIR=.proofread-reports
#   HARPER_BIN=harper-cli
#   VALE_BIN=vale
#
# PIPELINE DESIGN
#   - Harper checks spelling and grammar locally.
#   - LanguageTool provides a second grammar/style pass.
#   - Vale checks editorial consistency, terminology, and style rules.
#   - Findings are reports only. This script NEVER edits manuscript files.
#   - Exit status 0 means the checks ran; findings do not make it fail.
#     Exit status 1 means a checker failed; 2 means no checker was available
#     or no input files were found.
#
# LLM / CODING-AGENT INSTRUCTIONS
#   1. Inspect the reports and the relevant manuscript passages.
#   2. Treat findings as suggestions, not authoritative corrections.
#   3. Preserve voice, rhythm, dialogue, deliberate fragments, invented terms,
#      technical language, and character-specific speech.
#   4. Do not accept a change merely because two checkers agree; verify context.
#   5. Apply only clear corrections. Do not rewrite whole paragraphs to satisfy
#      a style checker.
#   6. Review the diff, then rerun this script. Report unresolved/ambiguous
#      findings instead of silently changing them.
#
# Suggested project-specific Vale vocabulary:
#   Add character names, company names, invented terminology, and intentional
#   spellings to a Vale vocabulary or custom rules. For Claws of the Harpy,
#   seed it with names such as Theo, Sophia, Valeria, Harpy, and the project's
#   established technical/in-world terms. Confirm exact spellings in the text.
#
set -uo pipefail

SCRIPT_NAME="$(basename "$0")"
LT_LANGUAGE="${LT_LANGUAGE:-en-US}"
HARPER_BIN="${HARPER_BIN:-harper-cli}"
VALE_BIN="${VALE_BIN:-vale}"
REPORT_DIR="${PROOFREAD_REPORT_DIR:-.proofread-reports}"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
HARPER_DICT="${HARPER_DICT:-$SCRIPT_DIR/.vale/styles/config/vocabularies/Claws/accept.txt}"
MODE="default"
FILES=()

usage() {
  cat <<EOF
Usage:
  $SCRIPT_NAME [--changed | --all] [file.md ...]

Options:
  --changed   Check book Markdown files changed or untracked relative to HEAD.
  --all       Check all book Markdown files (the default).
  -h, --help  Show this help.

Single-dash forms of the long options (-all, -changed) are also accepted.
With no arguments, checks all Markdown files under book/.
Reports are written to: $REPORT_DIR/
EOF
}

while (($#)); do
  case "$1" in
    --changed|-changed) MODE="changed"; shift ;;
    --all|-all) MODE="all"; shift ;;
    -h|--help|-help) usage; exit 0 ;;
    --) shift; while (($#)); do FILES+=("$1"); shift; done ;;
    -*) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    *) FILES+=("$1"); shift ;;
  esac
done

if ((${#FILES[@]} == 0)); then
  case "$MODE" in
    changed)
      if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
        echo "ERROR: --changed requires a Git repository." >&2
        exit 2
      fi
      while IFS= read -r -d '' f; do FILES+=("$f"); done < <(
        {
          git diff --name-only --diff-filter=ACMR -z HEAD -- 'book/*.md' 'book/*.markdown'
          git ls-files --others --exclude-standard -z -- 'book/*.md' 'book/*.markdown'
        }
      )
      ;;
    *)
      while IFS= read -r -d '' f; do FILES+=("$f"); done < <(
        find book \
          -type f \( -iname '*.md' -o -iname '*.markdown' \) -print0
      )
      ;;
  esac
fi

# Remove duplicate paths while preserving order.
declare -A seen=()
UNIQUE_FILES=()
for f in "${FILES[@]}"; do
  [[ -f "$f" ]] || { echo "WARNING: not a file; skipping: $f" >&2; continue; }
  if [[ -z "${seen["$f"]+x}" ]]; then
    seen["$f"]=1
    UNIQUE_FILES+=("$f")
  fi
done

if ((${#UNIQUE_FILES[@]} == 0)); then
  echo "No Markdown files to check."
  exit 2
fi

mkdir -p "$REPORT_DIR"
STAMP="$(date +%Y%m%d-%H%M%S)"
RUN_DIR="$REPORT_DIR/$STAMP"
mkdir -p "$RUN_DIR"

printf 'Proofreading %d file(s)\nReports: %s\n' "${#UNIQUE_FILES[@]}" "$RUN_DIR"
printf '%s\n' "${UNIQUE_FILES[@]}" > "$RUN_DIR/files.txt"

RAN=0
FAILED=0

# Resolve an executable from PATH, then from the per-user install directory.
resolve_bin() {
  local bin="$1"
  if [[ "$bin" == */* ]]; then
    [[ -x "$bin" ]] && printf '%s\n' "$bin"
  elif command -v "$bin" >/dev/null 2>&1; then
    command -v "$bin"
  elif [[ -x "$HOME/.local/bin/$bin" ]]; then
    printf '%s\n' "$HOME/.local/bin/$bin"
  else
    return 1
  fi
}

run_checker() {
  local name="$1"
  shift
  local report="$RUN_DIR/$name.txt"
  local tool_ran=0

  echo
  echo "===== $name ====="
  : > "$report"

  for file in "${UNIQUE_FILES[@]}"; do
    local output_file
    output_file="$(mktemp)"
    printf '\n--- %s ---\n' "$file" | tee -a "$report"
    "$@" "$file" >"$output_file" 2>&1
    local rc=$?
    cat "$output_file" | tee -a "$report"
    rm -f "$output_file"
    if ((rc > 1)); then
      printf '[checker exited with status %d]\n' "$rc" | tee -a "$report"
      FAILED=1
    fi
    tool_ran=1
  done

  if ((tool_ran)); then
    RAN=$((RAN + 1))
    echo "Saved: $report"
  fi
}

# Vale: JSON output is useful to both humans and coding agents.
if VALE_RESOLVED="$(resolve_bin "$VALE_BIN")"; then
  run_checker "vale" "$VALE_RESOLVED" --output=JSON --no-exit
else
  echo "SKIP Vale: '$VALE_BIN' not found."
fi

# Harper's CLI command is `harper-cli lint <file>`.
# The manuscript uses three ASCII dots "..." for ellipses, so allow both
# EllipsisLength and UseEllipsisCharacter to stay quiet.
if HARPER_RESOLVED="$(resolve_bin "$HARPER_BIN")"; then
  HARPER_ARGS=(lint --format compact --no-color --quiet)
  HARPER_ARGS+=(--ignore EllipsisLength,UseEllipsisCharacter)
  if [[ -f "$HARPER_DICT" ]]; then
    HARPER_ARGS+=(--user-dict-path "$HARPER_DICT")
  fi
  run_checker "harper" "$HARPER_RESOLVED" "${HARPER_ARGS[@]}"
else
  echo "SKIP Harper: '$HARPER_BIN' not found."
fi

# LanguageTool can be invoked through a wrapper or its standalone JAR.
if LT_RESOLVED="$(resolve_bin languagetool-commandline)"; then
  run_checker "languagetool" "$LT_RESOLVED" -l "$LT_LANGUAGE"
elif [[ -n "${LT_JAR:-}" && -f "${LT_JAR:-}" ]] && command -v java >/dev/null 2>&1; then
  run_checker "languagetool" java -jar "$LT_JAR" -l "$LT_LANGUAGE"
else
  echo "SKIP LanguageTool: install its CLI or set LT_JAR to the command-line JAR."
fi

echo
echo "===== Summary ====="
echo "Files checked: ${#UNIQUE_FILES[@]}"
echo "Checkers run:  $RAN"
echo "Report folder: $RUN_DIR"

if ((RAN == 0)); then
  echo "ERROR: no proofreading checker was available." >&2
  exit 2
fi
if ((FAILED)); then
  echo "One or more checkers reported a runtime error; inspect the reports." >&2
  exit 1
fi

echo "Finished. Findings are advisory; manuscript files were not modified."
exit 0
