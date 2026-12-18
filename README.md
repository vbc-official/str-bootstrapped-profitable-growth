# Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves (Tăng trưởng tự lực hiệu quả vốn và dự trữ tiền mặt theo mô hình Profit-First)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-bootstrapped-profitable-growth` | **License:** MIT

- **EN:** Designs a self-funded, cash-flow-positive operating system using Profit-First bank allocations, customer-funded growth loops, and disciplined reinvestment rules.
- **VI:** **Tăng trưởng tự lực hiệu quả vốn và dự trữ tiền mặt theo mô hình Profit-First** - Thiết kế hệ thống vận hành tự chủ dòng tiền dương bằng phân bổ tài khoản ngân hàng Profit-First, vòng lặp tăng trưởng từ doanh thu khách hàng và kỷ luật tái đầu tư chặt chẽ.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves** (**Tăng trưởng tự lực hiệu quả vốn và dự trữ tiền mặt theo mô hình Profit-First**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Building a profitable SaaS, productized service, or micro-business without raising venture capital.
- Transitioning a venture-backed startup toward default-alive profitability and founder control.
- Setting up tax, operating expense, and owner-distribution cash buckets.

**Sample Prompts (EN / VI):**
- *"Use `str-bootstrapped-profitable-growth` to execute Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves for my current project."*
- *"Áp dụng skill `str-bootstrapped-profitable-growth` (Tăng trưởng tự lực hiệu quả vốn và dự trữ tiền mặt theo mô hình Profit-First) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Pay profit and tax reserves first from incoming cash rather than hoping profit is left over at year-end.
- Fund growth through upfront annual prepays, high-margin services/setup fees, and fast CAC payback (< 3-6 months).
- Keep fixed overhead ultra-lean so a 20% revenue dip never threatens payroll.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Monthly Net Cash Receipts** | Real cash collected per month after refunds and payment processing fees. |
| **Fixed vs Variable Cost Base** | Baseline monthly survival nut (payroll, tools, rent) vs variable delivery costs. |
| **Tax & Owner Comp Targets** | Effective corporate/pass-through tax rate and target founder salary/distributions. |
| **Cash Reserve Goal** | Target months of operating expenses held in liquid reserve (typically 3-6 months). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Monthly Net Cash Receipts": "<Real cash collected per month after refunds and >",
  "Fixed vs Variable Cost Base": "<Baseline monthly survival nut (payroll, tools, r>",
  "Tax & Owner Comp Targets": "<Effective corporate/pass-through tax rate and ta>",
  "Cash Reserve Goal": "<Target months of operating expenses held in liqu>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Calculate Monthly Survival Threshold and Profit Targets
  - Sum all non-negotiable monthly operating costs plus fair founder base compensation.
  - Set target allocation percentages for Profit Reserve (5-15%), Tax Reserve (15-25%), Owner Pay, and Operating Expenses.

### Step 2: Implement Multi-Account Cash Allocation
  - Establish dedicated bank sub-accounts for Income, Profit/Reserve, Taxes, and Operating Expenses.
  - Transfer percentages on a bi-weekly cadence (e.g., 1st and 15th) so OpEx is forced to live within its envelope.

### Step 3: Engineer Customer-Funded Cash Loops
  - Introduce annual prepay incentives (15-20% discount) or paid onboarding packages to pull cash forward.
  - Require paid acquisition channels to pay back cash within <= 90-120 days.

### Step 4: Build 3-to-6-Month Liquid Reserve Buffer
  - Direct 50%+ of quarterly net profit into a high-yield Treasury/money-market reserve until hitting 3-6 months of OpEx.
  - Define strict rules for when the reserve can be tapped (emergency or high-ROI tested investment).

### Step 5: Set Quarterly Distribution and Reinvestment Rules
  - Evaluate excess cash above the reserve floor every quarter for owner distributions vs team/growth reinvestment.
  - Audit recurring overhead quarterly to prevent lifestyle or SaaS creep.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Real Revenue = Total Cash Collected - Cost of Materials/Subcontractors.
- Default-Alive Margin = (Monthly Net Cash In - Monthly Operating Burn) >= 0 without external financing.
- Target Emergency Reserve = 3 to 6 * Monthly Fixed Operating Expenses.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Spending 100% of bank cash on growth and getting blindsided by quarterly or annual tax bills.
- [!] Hiring full-time roles before recurring gross profit comfortably covers loaded salary + 20% buffer.
- [!] Using 12-18 month CAC payback targets meant for VC-funded companies when operating on cash flow.

### Verification Checklist
- [ ] Profit-First bank account allocation percentages and bi-weekly transfer schedule
- [ ] Monthly break-even and survival threshold calculation
- [ ] Annual prepay and short-payback cash-generation plan
- [ ] Quarterly tax reserve and owner distribution policy

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-bootstrapped-profitable-growth.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-bootstrapped-profitable-growth` (Windows) or `~/.gemini/config/plugins/str-bootstrapped-profitable-growth` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-bootstrapped-profitable-growth/` into `.agents/skills/str-bootstrapped-profitable-growth` or `.claude/skills/str-bootstrapped-profitable-growth`.

### Repository Layout / Cấu trúc tệp
```text
str-bootstrapped-profitable-growth/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-bootstrapped-profitable-growth/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
