#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="331"
SKILL_SLUG="gro-linkedin-b2b-paid-pipeline"
REPO_URL="https://github.com/vbc-official/gro-linkedin-b2b-paid-pipeline.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Account List (TAL) & ICP" "CSV of target company names/domains, employee headcount ranges, industries, and target job titles/seniorities."
  printf '  - %s: %s\n' "CRM Funnel Benchmarks" "Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Closed-Won rates, and average contract value (ACV)."
  printf '  - %s: %s\n' "Sales Cycle Length" "Median days from first touch to opportunity creation and closed-won deal."
  printf '  - %s: %s\n' "Content & Offer Assets" "Case studies, benchmark reports, interactive demos, and high-intent demo/audit offers."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Cleaned ABM audience matrix with match-rate verification and exclusion lists."
  printf '%s\n' "2. [ ] Cold + Warm campaign structure with Thought Leader and proof-based creative briefs."
  printf '%s\n' "3. [ ] CRM pipeline attribution setup and offline conversion sync spec."
  printf '%s\n' "4. [ ] Quarterly Cost-per-SQO and pipeline-influenced ROI dashboard."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
