# 02. SOC 2 Type II, ISO 27001 & Technical Control Review

| Field | Details |
| :--- | :--- |
| **Target Vendor** | Bramwell People Analytics, Inc. (Delaware C-Corp) |
| **Review ID** | TPRM-2026-041-SEC |
| **Artifacts Reviewed** | SOC 2 Type II Report (10-month audit window), ISO/IEC 27001:2022 Certificate, Pen-Test Summary (7 months old), Subprocessor & Architecture Brief |
| **Overall Control Rating** | **Deficient — Conditional Remediation Required** |

---

## 1. Control Findings & Gap Analysis

### Finding SEC-01 (High): Unvetted Fourth-Party LLM Subprocessor & Retention Ambiguity
* **Observation:** Bramwell People Analytics routes HR review summaries through an external commercial LLM API hosted in the United States. The vendor's subprocessor disclosure names a broad "AI Model Inference Provider" without naming the specific entity or contractually confirming a Zero Data Retention (ZDR) / non-training commitment on the specific API tier used.
* **Risk:** Employee compensation context and free-text performance notes could be retained in third-party logs or used for model improvement outside our organizational boundary.
* **Required Remediation:** Execute a binding addendum confirming ZDR/no-training on the production endpoint and naming the exact subprocessor prior to transmitting live HR data.

### Finding SEC-02 (High): Missing Offboarding / Token Revocation SLA on HRIS Integration
* **Observation:** The Workday-to-Bramwell integration uses a long-lived OAuth client secret with broad read access to employee records, and the vendor's technical documentation does not define a hard SLA for rotating credentials or revoking access upon contract termination or offboarding.
* **Risk:** A compromised or stale integration secret leaves a persistent read path into sensitive employee records even after relationship changes.
* **Required Remediation:** Enforce 90-day credential rotation, least-privilege field scoping (excluding unrestricted raw HR dumps where only specific fields are needed), and a maximum 24-hour credential/tenant revocation SLA upon termination.

### Finding SEC-03 (Medium): Incomplete Role-Based Access Control (RBAC) & Audit Logging Detail
* **Observation:** Bramwell supports SSO via Microsoft Entra ID, which is positive, but internal administrative roles inside the application lack granular separation between HR business partners and system administrators, and exportable audit logs do not capture individual view/export events of sensitive employee profiles.
* **Risk:** Over-broad internal access or unlogged bulk profile views complicate investigation if an insider or compromised account accesses HR data.
* **Required Remediation:** Map Entra ID groups to distinct least-privilege roles and enable immutable audit logging for profile views, score exports, and configuration changes.

### Finding SEC-04 (Low): Unverified Remediation Status on One Medium Pen-Test Item
* **Observation:** The penetration test summary (completed 7 months ago) notes one medium-severity API authorization issue and states remediation was "in progress," without retest confirmation attached to the initial evidence pack.
* **Risk:** An unverified authorization weakness on an ingestion endpoint could allow improper tenant or record access.
* **Required Remediation:** Provide written confirmation or retest evidence that the medium-severity authorization item is closed before production go-live.

---

## 2. Summary of Verified Strengths
* Encryption in transit (TLS 1.2+) and encryption at rest (AES-256) are documented across primary storage.
* SAML/OIDC Single Sign-On integration is supported, allowing centralized identity enforcement and rapid deprovisioning via Microsoft Entra ID.
* Annual penetration testing is practiced rather than skipped entirely.
