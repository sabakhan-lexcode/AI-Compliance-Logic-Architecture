# Case Studies: AI Governance, TPRM & Security Audits

Applied governance and technical security assessments combining legal/regulatory compliance with identity, data-flow, and infrastructure risk controls.

---

## 1. Flagship Governance & TPRM Case Studies

### [01. AI Vendor Risk Assessment — Bramwell People Analytics, Inc.](./01-ai-vendor-risk-assessment/)
* **Scope:** Tier 1 (Critical) vendor onboarding assessment (`TPRM-2026-041`) for an $84,000/year HR analytics and LLM-driven attrition/performance platform processing records for 1,200 employees (350 EU/EEA).
* **Outcome:** **Conditional Approval** subject to a 30-day cure window across four mandatory security, IAM, privacy, and human-oversight gates (reducing composite risk from `4.0 / 5.0` Critical → `2.2 / 5.0` Medium).
* **Deliverables:**
  1. [Vendor Intake & Inherent Risk Tiering](./01-ai-vendor-risk-assessment/01-vendor-intake-and-tiering.md) — Scope mapping, Workday/LLM architecture review, and 5-domain inherent risk scoring matrix.
  2. [SOC 2 Type II, ISO 27001 & Technical Control Review](./01-ai-vendor-risk-assessment/02-soc2-iso-evidence-review.md) — Assurance scope audit, four material security/IAM findings (`SEC-01`–`SEC-04`), and customer CUECs.
  3. [Legal & Regulatory Review: GDPR DPA, TIA & EU AI Act](./01-ai-vendor-risk-assessment/03-dpa-tia-and-eu-ai-act-review.md) — GDPR Art. 28/33 DPA redlines, EU SCCs / UK IDTA / Swiss FADP Transfer Impact Assessment, and EU AI Act Annex III / Art. 6(3) classification.
  4. [Executive Vendor Decision Memo](./01-ai-vendor-risk-assessment/04-executive-vendor-decision-memo.md) — Leadership decision brief, 30-day pre-launch conditions, inherent-vs.-residual risk calculation, and governance cadence.

---

## 2. Standalone Technical Security Audit Notes
* [Broken Object Level Authorization (IDOR) Audit Finding](./Audit_Finding_IDOR_Vulnerability.md) — Root-cause analysis and access-control remediation for identifier-based authorization flaws.
* [Session Lifecycle & Token Hardening Audit Finding](./Audit_Finding_Session_Timeout.md) — Technical review of session management weaknesses and identity boundary controls.
