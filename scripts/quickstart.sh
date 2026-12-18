#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="393"
SKILL_SLUG="str-bootstrapped-profitable-growth"
REPO_URL="https://github.com/vbc-official/str-bootstrapped-profitable-growth.git"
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
  printf '  - %s: %s\n' "Monthly Net Cash Receipts" "Real cash collected per month after refunds and payment processing fees."
  printf '  - %s: %s\n' "Fixed vs Variable Cost Base" "Baseline monthly survival nut (payroll, tools, rent) vs variable delivery costs."
  printf '  - %s: %s\n' "Tax & Owner Comp Targets" "Effective corporate/pass-through tax rate and target founder salary/distributions."
  printf '  - %s: %s\n' "Cash Reserve Goal" "Target months of operating expenses held in liquid reserve (typically 3-6 months)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Profit-First bank account allocation percentages and bi-weekly transfer schedule"
  printf '%s\n' "2. [ ] Monthly break-even and survival threshold calculation"
  printf '%s\n' "3. [ ] Annual prepay and short-payback cash-generation plan"
  printf '%s\n' "4. [ ] Quarterly tax reserve and owner distribution policy"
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
