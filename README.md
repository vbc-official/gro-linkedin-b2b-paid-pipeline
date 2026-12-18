# Account-Based LinkedIn Ads Targeting and Pipeline Attribution (Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-linkedin-b2b-paid-pipeline` | **License:** MIT

- **EN:** Builds account-based LinkedIn Ads campaigns, buying-committee segmentation, and CRM pipeline attribution to prove B2B revenue ROI.
- **VI:** **Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B** - Triển khai chiến dịch LinkedIn Ads theo tài khoản mục tiêu (ABM), phân khúc hội đồng mua hàng và gắn kết dữ liệu CRM pipeline để chứng minh ROI doanh thu B2B.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Account-Based LinkedIn Ads Targeting and Pipeline Attribution** (**Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- B2B LinkedIn Ads generate cheap Lead Gen Form fills that never convert to Sales Qualified Opportunities (SQOs).
- Marketing needs to align paid social spend directly with a Sales Target Account List (TAL).
- High CPCs ($8-$20+) require strict audience hygiene and multi-touch pipeline measurement.

**Sample Prompts (EN / VI):**
- *"Use `gro-linkedin-b2b-paid-pipeline` to execute Account-Based LinkedIn Ads Targeting and Pipeline Attribution for my current project."*
- *"Áp dụng skill `gro-linkedin-b2b-paid-pipeline` (Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Account-Based LinkedIn Ads Targeting and Pipeline Attribution."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Optimize for Sales Pipeline and Closed-Won Revenue, never raw Cost-Per-Lead (CPL).
- Segment campaigns by buying-committee role (Economic Buyer vs. Technical Champion) and funnel stage.
- Disable LinkedIn Audience Network and Audience Expansion on strict ABM campaigns.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Account List (TAL) & ICP** | CSV of target company names/domains, employee headcount ranges, industries, and target job titles/seniorities. |
| **CRM Funnel Benchmarks** | Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Closed-Won rates, and average contract value (ACV). |
| **Sales Cycle Length** | Median days from first touch to opportunity creation and closed-won deal. |
| **Content & Offer Assets** | Case studies, benchmark reports, interactive demos, and high-intent demo/audit offers. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Account List (TAL) & ICP": "<CSV of target company names/domains, employee he>",
  "CRM Funnel Benchmarks": "<Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Close>",
  "Sales Cycle Length": "<Median days from first touch to opportunity crea>",
  "Content & Offer Assets": "<Case studies, benchmark reports, interactive dem>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Clean and Upload ABM Account Lists
  - Format the Target Account List with company name, website domain, and LinkedIn Page URL for >= 70% match rate.
  - Layer job function + seniority (or exact job titles) while excluding competitors, students, interns, and existing customers.

### Step 2: Build Full-Funnel Layering
  - Cold Layer (60-70% budget): Thought Leader Ads, customer proof, and problem-education content optimized for engagement/clicks.
  - Warm Retargeting Layer (30-40% budget): Retarget 90-day website visitors, 50%+ video viewers, and ad engagers with demo/audit CTAs.

### Step 3: Harden Campaign Delivery Settings
  - Turn OFF 'Enable Audience Expansion' and 'LinkedIn Audience Network' to prevent off-ICP impression bleed.
  - Use Manual Bidding (starting slightly below suggested range) for high-volume impression/click control when budgets are large.

### Step 4: Connect CRM Offline Conversions
  - Integrate LinkedIn Conversions API or CRM sync (HubSpot/Salesforce) to send SQL and Closed-Won stages back to Campaign Manager.
  - Track company-level engagement signals (impressions/clicks per target account) in CRM for outbound SDR prioritization.

### Step 5: Evaluate Pipeline Velocity and ROAS
  - Compare influenced pipeline and closed-won deal velocity between exposed TAL accounts vs. an unexposed control group.
  - Reallocate budget quarterly toward job functions and creative formats driving the lowest Cost per SQO.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Max Allowable Cost per SQL = (Target ACV x SQL-to-Win Rate x Gross Margin %) / Target LTV:CAC Ratio.
- Minimum Viable ABM Audience Size: 20,000-50,000 members for cold campaigns; >= 1,000 for retargeting.
- Always disable Audience Expansion on ABM campaigns; otherwise LinkedIn spends outside your TAL.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using LinkedIn Lead Gen Forms with auto-fill personal emails for cold traffic without qualification questions.
- [!] Evaluating LinkedIn Ads on 7-day last-click attribution when the B2B sales cycle is 90-180 days.
- [!] Running only 'Book a Demo' ads to cold ICP audiences who have zero brand awareness.

### Verification Checklist
- [ ] Cleaned ABM audience matrix with match-rate verification and exclusion lists.
- [ ] Cold + Warm campaign structure with Thought Leader and proof-based creative briefs.
- [ ] CRM pipeline attribution setup and offline conversion sync spec.
- [ ] Quarterly Cost-per-SQO and pipeline-influenced ROI dashboard.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-linkedin-b2b-paid-pipeline.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-linkedin-b2b-paid-pipeline` (Windows) or `~/.gemini/config/plugins/gro-linkedin-b2b-paid-pipeline` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-linkedin-b2b-paid-pipeline/` into `.agents/skills/gro-linkedin-b2b-paid-pipeline` or `.claude/skills/gro-linkedin-b2b-paid-pipeline`.

### Repository Layout / Cấu trúc tệp
```text
gro-linkedin-b2b-paid-pipeline/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-linkedin-b2b-paid-pipeline/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
