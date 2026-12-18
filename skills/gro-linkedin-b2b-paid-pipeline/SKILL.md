---
name: gro-linkedin-b2b-paid-pipeline
description: >-
  Use when: B2B LinkedIn Ads generate cheap Lead Gen Form fills that never convert to Sales Qualified Opportunities (SQOs). Builds account-based LinkedIn Ads campaigns, buying-committee segmentation, and CRM pipeline attribution to prove B2B revenue ROI. Produces: Cleaned ABM audience matrix with match-rate verification and exclusion lists. | Kích hoạt khi cần: Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B - Triển khai chiến dịch LinkedIn Ads theo tài khoản mục tiêu (ABM), phân khúc hội đồng mua hàng và gắn kết dữ liệu CRM pipeline để chứng minh ROI doanh thu B2B..
---

# Account-Based LinkedIn Ads Targeting and Pipeline Attribution (Nhắm mục tiêu LinkedIn Ads theo tài khoản và đo lường Pipeline B2B)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-linkedin-b2b-paid-pipeline`
> **VI Summary:** Triển khai chiến dịch LinkedIn Ads theo tài khoản mục tiêu (ABM), phân khúc hội đồng mua hàng và gắn kết dữ liệu CRM pipeline để chứng minh ROI doanh thu B2B.

## 1. When to Use / Khi nào kích hoạt
- B2B LinkedIn Ads generate cheap Lead Gen Form fills that never convert to Sales Qualified Opportunities (SQOs).
- Marketing needs to align paid social spend directly with a Sales Target Account List (TAL).
- High CPCs ($8-$20+) require strict audience hygiene and multi-touch pipeline measurement.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Optimize for Sales Pipeline and Closed-Won Revenue, never raw Cost-Per-Lead (CPL).
- Segment campaigns by buying-committee role (Economic Buyer vs. Technical Champion) and funnel stage.
- Disable LinkedIn Audience Network and Audience Expansion on strict ABM campaigns.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Account List (TAL) & ICP** | CSV of target company names/domains, employee headcount ranges, industries, and target job titles/seniorities. |
| **CRM Funnel Benchmarks** | Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Closed-Won rates, and average contract value (ACV). |
| **Sales Cycle Length** | Median days from first touch to opportunity creation and closed-won deal. |
| **Content & Offer Assets** | Case studies, benchmark reports, interactive demos, and high-intent demo/audit offers. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Max Allowable Cost per SQL = (Target ACV x SQL-to-Win Rate x Gross Margin %) / Target LTV:CAC Ratio.
- Minimum Viable ABM Audience Size: 20,000-50,000 members for cold campaigns; >= 1,000 for retargeting.
- Always disable Audience Expansion on ABM campaigns; otherwise LinkedIn spends outside your TAL.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using LinkedIn Lead Gen Forms with auto-fill personal emails for cold traffic without qualification questions.
- [!] Evaluating LinkedIn Ads on 7-day last-click attribution when the B2B sales cycle is 90-180 days.
- [!] Running only 'Book a Demo' ads to cold ICP audiences who have zero brand awareness.

### Verification Checklist
- [ ] Cleaned ABM audience matrix with match-rate verification and exclusion lists.
- [ ] Cold + Warm campaign structure with Thought Leader and proof-based creative briefs.
- [ ] CRM pipeline attribution setup and offline conversion sync spec.
- [ ] Quarterly Cost-per-SQO and pipeline-influenced ROI dashboard.
