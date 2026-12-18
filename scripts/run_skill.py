#!/usr/bin/env python3
"""Python runner and input validator for gro-linkedin-b2b-paid-pipeline."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
