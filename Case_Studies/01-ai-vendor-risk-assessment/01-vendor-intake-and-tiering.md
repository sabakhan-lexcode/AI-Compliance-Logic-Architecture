# 01. Vendor Intake & Inherent Risk Tiering

| Field | Details |
| :--- | :--- |
| **Vendor Name** | Bramwell People Analytics, Inc. (Delaware C-Corp, HQ: Austin, TX) |
| **Review ID** | TPRM-2026-041 |
| **Business Owner** | VP of People Operations |
| **Reviewer** | TPRM & AI Governance Analyst |
| **Proposed Contract Value** | $84,000 / year (Annual SaaS Subscription) |
| **Inherent Risk Tier** | **Tier 1 — Critical Risk** |

---

## 1. Functional Scope & Architecture Summary
Bramwell People Analytics ingests structured HR records and unstructured performance review notes from Workday via a nightly REST API sync, then routes text prompts to a third-party Large Language Model (LLM) API to generate:
1. Employee flight-risk (attrition) probability scores (`0–100`).
2. Automated summaries of annual peer/manager feedback.
3. Recommended promotion-readiness flags for HR business partners.

## 2. Inherent Risk Scoring Matrix
Each risk domain is scored from `1` (Low) to `5` (Critical) prior to evaluating vendor controls.

| Risk Domain | Score (1–5) | Operational & Legal Justification |
| :--- | :---: | :--- |
| **Data Sensitivity & Privacy** | **5 / 5** | Processes special-risk HR/employment data, salary bands, and free-text performance evaluations for 1,200 employees, including 350 EU data subjects under GDPR. |
| **AI & Algorithmic Impact** | **5 / 5** | Evaluates workers and influences promotion/retention decisions—triggering High-Risk AI system scrutiny under **EU AI Act Annex III, Section 4(b)**. |
| **Integration & IAM Blast Radius** | **4 / 5** | Requires read-level OAuth API access to Workday HRIS records and SAML/OIDC Single Sign-On (SSO) integration via Microsoft Entra ID. |
| **Fourth-Party / Subprocessor Chain** | **4 / 5** | Relies on external hyperscale cloud hosting (AWS us-east-1) plus an external foundational LLM provider for text summarization and scoring. |
| **Business Continuity & Availability** | **2 / 5** | Non-real-time analytical tool; a 48-hour outage delays HR reporting but does not halt payroll or core production operations. |

**Composite Inherent Risk Score:** **4.0 / 5.0 (Tier 1 — Critical)**

## 3. Mandatory Due Diligence Triggered
Because Bramwell People Analytics is classified as **Tier 1 — Critical**, standard questionnaire self-attestation is insufficient. The vendor must provide:
* Current **SOC 2 Type II** report (covering Security, Availability, and Confidentiality) and **ISO/IEC 27001:2022** certification.
* Independent third-party penetration test executive summary (less than 12 months old).
* Complete subprocessor register, including exact LLM API data-retention and model-training terms.
* Executed **GDPR Data Processing Addendum (DPA)** with EU Standard Contractual Clauses (SCCs) and Transfer Impact Assessment (TIA) inputs.
* Technical documentation detailing human-oversight controls, bias testing, and explainability for EU AI Act compliance.
