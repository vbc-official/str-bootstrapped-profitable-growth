#!/usr/bin/env python3
"""Python runner and input validator for str-bootstrapped-profitable-growth."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "393",
  "slug": "str-bootstrapped-profitable-growth",
  "title": "Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves",
  "description": "Designs a self-funded, cash-flow-positive operating system using Profit-First bank allocations, customer-funded growth loops, and disciplined reinvestment rules.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Monthly Net Cash Receipts",
      "detail": "Real cash collected per month after refunds and payment processing fees."
    },
    {
      "field": "Fixed vs Variable Cost Base",
      "detail": "Baseline monthly survival nut (payroll, tools, rent) vs variable delivery costs."
    },
    {
      "field": "Tax & Owner Comp Targets",
      "detail": "Effective corporate/pass-through tax rate and target founder salary/distributions."
    },
    {
      "field": "Cash Reserve Goal",
      "detail": "Target months of operating expenses held in liquid reserve (typically 3-6 months)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Calculate Monthly Survival Threshold and Profit Targets",
      "actions": [
        "Sum all non-negotiable monthly operating costs plus fair founder base compensation.",
        "Set target allocation percentages for Profit Reserve (5-15%), Tax Reserve (15-25%), Owner Pay, and Operating Expenses."
      ]
    },
    {
      "stepTitle": "Implement Multi-Account Cash Allocation",
      "actions": [
        "Establish dedicated bank sub-accounts for Income, Profit/Reserve, Taxes, and Operating Expenses.",
        "Transfer percentages on a bi-weekly cadence (e.g., 1st and 15th) so OpEx is forced to live within its envelope."
      ]
    },
    {
      "stepTitle": "Engineer Customer-Funded Cash Loops",
      "actions": [
        "Introduce annual prepay incentives (15-20% discount) or paid onboarding packages to pull cash forward.",
        "Require paid acquisition channels to pay back cash within <= 90-120 days."
      ]
    },
    {
      "stepTitle": "Build 3-to-6-Month Liquid Reserve Buffer",
      "actions": [
        "Direct 50%+ of quarterly net profit into a high-yield Treasury/money-market reserve until hitting 3-6 months of OpEx.",
        "Define strict rules for when the reserve can be tapped (emergency or high-ROI tested investment)."
      ]
    },
    {
      "stepTitle": "Set Quarterly Distribution and Reinvestment Rules",
      "actions": [
        "Evaluate excess cash above the reserve floor every quarter for owner distributions vs team/growth reinvestment.",
        "Audit recurring overhead quarterly to prevent lifestyle or SaaS creep."
      ]
    }
  ],
  "rules": [
    "Real Revenue = Total Cash Collected - Cost of Materials/Subcontractors.",
    "Default-Alive Margin = (Monthly Net Cash In - Monthly Operating Burn) >= 0 without external financing.",
    "Target Emergency Reserve = 3 to 6 * Monthly Fixed Operating Expenses."
  ],
  "pitfalls": [
    "Spending 100% of bank cash on growth and getting blindsided by quarterly or annual tax bills.",
    "Hiring full-time roles before recurring gross profit comfortably covers loaded salary + 20% buffer.",
    "Using 12-18 month CAC payback targets meant for VC-funded companies when operating on cash flow."
  ],
  "checklist": [
    "Profit-First bank account allocation percentages and bi-weekly transfer schedule",
    "Monthly break-even and survival threshold calculation",
    "Annual prepay and short-payback cash-generation plan",
    "Quarterly tax reserve and owner distribution policy"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
