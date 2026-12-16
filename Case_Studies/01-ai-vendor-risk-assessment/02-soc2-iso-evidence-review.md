# 02. SOC 2 Type II, ISO 27001 & Technical Control Review

| Field | Details |
| :--- | :--- |
| **Target Vendor** | Bramwell People Analytics, Inc. (Delaware C-Corp) |
| **Review ID** | TPRM-2026-041-SEC |
| **Artifacts Reviewed** | SOC 2 Type II Report (10-month audit window + Bridge Letter), ISO/IEC 27001:2022 Certificate & Statement of Applicability (SoA), External Pen-Test Summary (7 months old), Subprocessor & Architecture Brief |
| **Overall Control Rating** | **Deficient — Conditional Remediation Required** |

---

## 1. Assurance Scope & Baseline Verification
* **SOC 2 Type II Coverage:** Unqualified opinion covering a 10-month initial Type II observation window (Security and Availability Trust Services Criteria; **Confidentiality** criteria omitted), supported by a signed management bridge letter covering the subsequent period.
* **ISO/IEC 27001:2022 Alignment:** Valid accredited certificate covering core SaaS infrastructure on `AWS us-east-1`; however, the Statement of Applicability (SoA) does not explicitly document third-party LLM API governance controls.
* **Verified Technical Baseline:** Enforces TLS 1.2+ in transit, AES-256 encryption at rest with logical `tenant_id` database isolation, SAML 2.0/OIDC Single Sign-On (SSO) via Microsoft Entra ID, and annual third-party penetration testing.

---

## 2. Material Control Findings & Gap Analysis

### Finding SEC-01 (High): Unvetted Fourth-Party LLM Subprocessor & Retention Ambiguity
* **Observation:** Bramwell People Analytics routes employee review text through an external commercial LLM API hosted in the United States. The subprocessor disclosure lists a generic "AI Model Inference Provider" without naming the legal entity or providing contractual proof of a **Zero Data Retention (ZDR)** and non-training configuration on the production API tier.
* **Risk:** Employee compensation context and free-text performance evaluations could be retained in third-party inference logs or used for model fine-tuning outside our organizational control boundary.
* **Required Remediation:** Disclose the exact legal subprocessor entity and execute a binding addendum confirming ZDR and zero model training on the production API endpoint prior to ingesting live HR data.

### Finding SEC-02 (High): Missing Offboarding & Token Revocation SLA on HRIS Integration
* **Observation:** The Workday-to-Bramwell connector relies on a long-lived OAuth client secret scoped to broad employee record endpoints, and Bramwell's security documentation lacks a binding SLA for secret rotation or token revocation upon contract termination.
* **Risk:** A leaked or stale OAuth secret maintains an unmonitored read path into sensitive Workday HR records after offboarding or contract expiration.
* **Required Remediation:** Enforce 90-day OAuth credential rotation, restrict API scopes to minimum required employee attributes (excluding raw payroll/tax fields), and commit to a hard 24-hour credential and tenant-purge SLA upon termination.

### Finding SEC-03 (Medium): Coarse Internal RBAC & Missing Read/Export Audit Logs
* **Observation:** While Bramwell supports SAML/OIDC SSO via Microsoft Entra ID, internal application permissions lack granular separation between HR business partners and platform administrators, and exportable audit logs do not record individual profile views or bulk score exports.
* **Risk:** Over-privileged internal accounts or unlogged bulk exports impair forensic attribution in the event of unauthorized insider access or session hijacking.
* **Required Remediation:** Map Entra ID security groups to distinct least-privilege roles and enable immutable, exportable audit logs capturing profile views, score exports, and permission changes.

### Finding SEC-04 (Medium): Unverified Closure of API Authorization Defect in Pen-Test Report
* **Observation:** The independent penetration test summary (completed 7 months ago) identifies one medium-severity API authorization defect (improper object-level access validation) marked as "remediation in progress," with no follow-up retest attestation included in the evidence package.
* **Risk:** An unverified Broken Object Level Authorization (BOLA) flaw on an API endpoint could allow cross-tenant or unauthorized record retrieval.
* **Required Remediation:** Deliver formal third-party retest verification confirming closure of the API authorization finding prior to production go-live.

---

## 3. Complementary User Entity Controls (CUECs) Assigned to Customer
To rely on Bramwell's SOC 2 control environment, our internal IAM and People Operations teams must enforce:
1. **Entra ID Conditional Access:** Mandate phishing-resistant MFA and block legacy authentication protocols for all users accessing Bramwell via SSO.
2. **Workday Integration Least Privilege:** Configure a dedicated Workday Integration System User (ISU) restricted strictly to approved employee fields and active EU/global scope boundaries.
3. **Quarterly Access Reviews:** Audit Entra ID role assignments every 90 days to revoke access for transferred or departed HR personnel.
