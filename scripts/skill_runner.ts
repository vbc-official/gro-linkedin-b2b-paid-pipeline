import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "331",
  "slug": "gro-linkedin-b2b-paid-pipeline",
  "title": "Account-Based LinkedIn Ads Targeting and Pipeline Attribution",
  "description": "Builds account-based LinkedIn Ads campaigns, buying-committee segmentation, and CRM pipeline attribution to prove B2B revenue ROI.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Account List (TAL) & ICP",
      "detail": "CSV of target company names/domains, employee headcount ranges, industries, and target job titles/seniorities."
    },
    {
      "field": "CRM Funnel Benchmarks",
      "detail": "Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Closed-Won rates, and average contract value (ACV)."
    },
    {
      "field": "Sales Cycle Length",
      "detail": "Median days from first touch to opportunity creation and closed-won deal."
    },
    {
      "field": "Content & Offer Assets",
      "detail": "Case studies, benchmark reports, interactive demos, and high-intent demo/audit offers."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Clean and Upload ABM Account Lists",
      "actions": [
        "Format the Target Account List with company name, website domain, and LinkedIn Page URL for >= 70% match rate.",
        "Layer job function + seniority (or exact job titles) while excluding competitors, students, interns, and existing customers."
      ]
    },
    {
      "stepTitle": "Build Full-Funnel Layering",
      "actions": [
        "Cold Layer (60-70% budget): Thought Leader Ads, customer proof, and problem-education content optimized for engagement/clicks.",
        "Warm Retargeting Layer (30-40% budget): Retarget 90-day website visitors, 50%+ video viewers, and ad engagers with demo/audit CTAs."
      ]
    },
    {
      "stepTitle": "Harden Campaign Delivery Settings",
      "actions": [
        "Turn OFF 'Enable Audience Expansion' and 'LinkedIn Audience Network' to prevent off-ICP impression bleed.",
        "Use Manual Bidding (starting slightly below suggested range) for high-volume impression/click control when budgets are large."
      ]
    },
    {
      "stepTitle": "Connect CRM Offline Conversions",
      "actions": [
        "Integrate LinkedIn Conversions API or CRM sync (HubSpot/Salesforce) to send SQL and Closed-Won stages back to Campaign Manager.",
        "Track company-level engagement signals (impressions/clicks per target account) in CRM for outbound SDR prioritization."
      ]
    },
    {
      "stepTitle": "Evaluate Pipeline Velocity and ROAS",
      "actions": [
        "Compare influenced pipeline and closed-won deal velocity between exposed TAL accounts vs. an unexposed control group.",
        "Reallocate budget quarterly toward job functions and creative formats driving the lowest Cost per SQO."
      ]
    }
  ],
  "rules": [
    "Max Allowable Cost per SQL = (Target ACV x SQL-to-Win Rate x Gross Margin %) / Target LTV:CAC Ratio.",
    "Minimum Viable ABM Audience Size: 20,000-50,000 members for cold campaigns; >= 1,000 for retargeting.",
    "Always disable Audience Expansion on ABM campaigns; otherwise LinkedIn spends outside your TAL."
  ],
  "pitfalls": [
    "Using LinkedIn Lead Gen Forms with auto-fill personal emails for cold traffic without qualification questions.",
    "Evaluating LinkedIn Ads on 7-day last-click attribution when the B2B sales cycle is 90-180 days.",
    "Running only 'Book a Demo' ads to cold ICP audiences who have zero brand awareness."
  ],
  "checklist": [
    "Cleaned ABM audience matrix with match-rate verification and exclusion lists.",
    "Cold + Warm campaign structure with Thought Leader and proof-based creative briefs.",
    "CRM pipeline attribution setup and offline conversion sync spec.",
    "Quarterly Cost-per-SQO and pipeline-influenced ROI dashboard."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
