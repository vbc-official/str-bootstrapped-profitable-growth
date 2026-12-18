#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
