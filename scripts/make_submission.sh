#!/bin/bash
# Usage: scripts/make_submission.sh
#   Collects the report PDF, the slide and a code zip into submission/.
#   The zip holds this repo (last commit) plus the AI v1 branch in ai_v1/.
set -eu
R="$(cd "$(dirname "$0")/.." && pwd)"; cd "$R"
O="$R/submission"; mkdir -p "$O"
T="$(mktemp -d)"; mkdir -p "$T/esch384_code/ai_v1"
git archive HEAD README.md docs ref rtl tb scripts syn slides sim | tar -x -C "$T/esch384_code"
git archive own-attempt rtl tb scripts ref syn | tar -x -C "$T/esch384_code/ai_v1"
(cd "$T" && zip -qr esch384_code.zip esch384_code)
cp "$T/esch384_code.zip" "$O/"
cp docs/report/main.pdf "$O/esch384_report.pdf"
cp slides/esch384_results.pptx "$O/esch384_slide.pptx"
(cd docs && zip -qr "$T/esch384_report_latex.zip" report -x 'report/main.pdf')
cp "$T/esch384_report_latex.zip" "$O/"
rm -rf "$T"; ls -la "$O"
