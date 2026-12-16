# 04. Executive Vendor Decision Memo

| Field | Details |
| :--- | :--- |
| **TO** | VP of People Operations (Business Owner); CISO; Head of Legal & Compliance |
| **FROM** | TPRM & AI Governance Review |
| **DATE** | December 2026 |
| **SUBJECT** | Vendor Risk Decision — Bramwell People Analytics, Inc. (`TPRM-2026-041`) |
| **COMMERCIAL SCOPE** | $84,000 / year Annual SaaS Subscription (1,200 Global Employees / 350 EU/EEA Staff) |

---

## 1. Executive Decision
**DECISION: CONDITIONAL APPROVAL (GATED ONBOARDING — HARD BLOCK ON PRODUCTION PII & AUTONOMOUS AI SCORING)**

Bramwell People Analytics, Inc. is classified as **Tier 1 — Critical Inherent Risk (`4.0 / 5.0`)** because it ingests Workday HR records, salary bands, and performance evaluations for 1,200 employees (including 350 EU/EEA staff) and routes free-text feedback to an external US-hosted LLM API to generate employee attrition and promotion-readiness scores.

While Bramwell maintains baseline encryption (`TLS 1.2+` / `AES-256`), `AWS us-east-1` logical tenant isolation, and SAML/OIDC SSO via Microsoft Entra ID, evidence review identified **four material security gaps (`SEC-01`–`SEC-04`)** and **unacceptable DPA/AI governance terms**.

We recommend **Conditional Approval** over outright rejection, subject to **four mandatory remediation conditions** that must be closed and verified within **30 calendar days** (and prior to any production Workday/Entra ID data sync). If Bramwell fails to satisfy these conditions within 30 days, this decision automatically converts to **Formal Rejection**.

---

## 2. Four Mandatory Pre-Launch Conditions (30-Day Cure Window)

1. **Condition 1 — Contractual Privacy & Cross-Border Transfer Execution (GDPR Arts. 28 & 33):**
   * Execute our redlined Data Processing Addendum (DPA) prohibiting customer data or prompt usage for generalized/third-party model training (`Art. 28(3)(a)`), mandating 30-day advance written notice and objection rights for subprocessors with full flow-down liability (`Art. 28(2) & (4)`), enforcing 30-day post-termination data deletion and 90-day backup purge (`Art. 28(3)(g)`), and capping breach notification at **24–36 hours** (`Art. 33`).
   * Execute **EU Standard Contractual Clauses (Module Two)**, the **UK International Data Transfer Addendum (IDTA)**, and the **Swiss FADP addendum**, supported by a signed **Transfer Impact Assessment (TIA)** prior to transferring EU/EEA/UK employee records.

2. **Condition 2 — LLM Subprocessor Disclosure & Zero Data Retention (`SEC-01`):**
   * Disclose the exact legal entity of the fourth-party US LLM inference provider and execute a binding technical/contractual addendum confirming **Zero Data Retention (ZDR)** and zero model training on the active production API endpoint.

3. **Condition 3 — IAM Hardening, Audit Logging & Pen-Test Closure (`SEC-02`, `SEC-03`, `SEC-04`):**
   * Replace long-lived credentials with scoped OAuth secrets subject to **90-day rotation** and a binding **24-hour revocation/purge SLA** upon termination (`SEC-02`).
   * Map Microsoft Entra ID groups to least-privilege internal roles separating HR business partners from platform administrators, and enable immutable, exportable audit logs for profile views and score exports (`SEC-03`).
   * Deliver formal third-party retest verification confirming closure of the medium-severity API Broken Object Level Authorization (BOLA) defect (`SEC-04`).

4. **Condition 4 — EU AI Act High-Risk & Automated Decision-Making Guardrails (GDPR Art. 22 & EU AI Act Annex III):**
   * Because Bramwell profiles employees to evaluate performance and retention, it is a **High-Risk AI system** under **EU AI Act Annex III, Section 4(b)** (barred from the **Article 6(3)** preparatory exception and currently enforceable under **Article 113** as of August 2, 2026) and is restricted by **GDPR Article 22**.
   * Establish a binding HR Standard Operating Procedure (SOP) prohibiting solely automated hiring, termination, compensation, or disciplinary decisions—restricting Bramwell outputs strictly to *advisory inputs* reviewed by a trained human manager—and strip unnecessary free-text sensitive notes prior to ingestion.

---

## 3. Inherent vs. Residual Risk Calculation
Assuming Bramwell closes Conditions 1–4 within 30 days and internal teams execute the required Complementary User Entity Controls (CUECs), composite risk drops from **Critical (`4.0 / 5.0`)** to **Medium (`2.2 / 5.0`)**:

| Risk Domain | Inherent Score | Risk-Reducing Controls & CUECs Applied | Residual Score |
| :--- | :---: | :--- | :---: |
| **Data Sensitivity & Privacy** | **5 / 5** | Redlined DPA, ZDR addendum (`SEC-01`), EU SCCs/UK IDTA + signed TIA, and Workday field minimization. | **2 / 5** |
| **AI & Algorithmic Impact** | **5 / 5** | Hard block on autonomous decisions (GDPR Art. 22 / EU AI Act Art. 14), HR human-in-the-loop SOP, and Art. 50 employee transparency notice. | **3 / 5** |
| **Integration & IAM Blast Radius** | **4 / 5** | Dedicated Workday Integration System User (ISU), 90-day OAuth rotation / 24h revocation (`SEC-02`), Entra ID conditional access MFA, and granular RBAC/logging (`SEC-03`). | **2 / 5** |
| **Fourth-Party / Subprocessor Chain** | **4 / 5** | Named LLM subprocessor disclosure, contractual ZDR lock, 30-day subprocessor objection right, and GDPR Art. 28(4) liability. | **2 / 5** |
| **Business Continuity & Availability** | **2 / 5** | Non-real-time analytics workflow; SOC 2 Type II Availability coverage verified with no payroll/production dependency. | **2 / 5** |
| **Composite Risk Rating** | **4.0 / 5.0 (Critical)** | **All 4 Pre-Launch Conditions + Internal CUECs Verified** | **2.2 / 5.0 (Medium)** |

---

## 4. Risk Acceptance, Internal CUECs & Governance Cadence
* **Internal Customer Obligations (CUECs):** Prior to production enablement, Enterprise IAM must enforce phishing-resistant MFA via Entra ID Conditional Access, configure a field-restricted Workday ISU, and schedule **90-day access reviews**. People Operations must issue employee transparency notices before rollout.
* **Residual Risk Sign-Off:** Upon Security and Legal sign-off on Conditions 1–4, the **VP of People Operations** formally accepts the **Medium (`2.2 / 5.0`)** residual operational risk.
* **Ongoing Monitoring:** Full TPRM and AI governance re-assessment every **12 months**, or immediately upon any subprocessor change, LLM model upgrade, or expansion of HR data fields.
