# Case Study 01: End-to-End SaaS & AI Vendor Risk Assessment ("Bramwell People Analytics")

## Overview
This case study simulates a complete Third-Party Risk Management (TPRM) and AI Governance review for **Bramwell People Analytics**, a fictional third-party SaaS platform offering AI-driven employee attrition prediction, performance scoring, and candidate screening.

The objective is to demonstrate how legal analysis (LL.B), enterprise IAM/endpoint operational reality, and regulatory frameworks (GDPR, SOC 2 Type II, ISO 27001, EU AI Act) combine into a defensible, business-enabling vendor decision.

## Business Context
* **Requesting Department:** People Operations (HR)
* **Proposed Scope:** Integrate Bramwell People Analytics with the company’s core HRIS (Workday) and Identity Provider (Microsoft Entra ID) via API/SSO for 1,200 global employees (including 350 EU/EEA staff).
* **Data Involved:** Employee names, corporate emails, job titles, compensation bands, performance review text, manager notes, and tenure history.
* **Final Recommendation:** **Conditional Approval** (Hard launch block on automated decision-making features and non-zero-retention LLM endpoints until 4 mandatory remediation conditions are met within 30 days).

## Artifact Index
1. **[01-vendor-intake-and-tiering.md](./01-vendor-intake-and-tiering.md):** Inherent risk scoring, data classification, system integration blast-radius review, and criticality tier assignment (`Tier 1 - Critical`).
2. **[02-soc2-iso-evidence-review.md](./02-soc2-iso-evidence-review.md):** Technical review of the vendor's SOC 2 Type II report, ISO 27001:2022 certificate, penetration test summary, and subprocessor architecture—identifying four material control gaps.
3. **[03-dpa-tia-and-eu-ai-act-review.md](./03-dpa-tia-and-eu-ai-act-review.md):** Legal redlines to the vendor's Data Processing Addendum (DPA), Transfer Impact Assessment (TIA) for US cloud hosting, and EU AI Act Annex III High-Risk classification analysis.
4. **[04-executive-vendor-decision-memo.md](./04-executive-vendor-decision-memo.md):** 2-page executive decision memo calculating inherent vs. residual risk and defining legally binding onboarding conditions.
