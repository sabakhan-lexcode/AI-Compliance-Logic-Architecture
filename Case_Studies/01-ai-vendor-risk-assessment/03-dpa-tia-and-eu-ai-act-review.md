# 03. Legal & Regulatory Review: GDPR DPA, TIA & EU AI Act

| Field | Details |
| :--- | :--- |
| **Target Vendor** | Bramwell People Analytics, Inc. |
| **Review ID** | TPRM-2026-041-LEG |
| **Jurisdictions / Frameworks** | GDPR (EU/EEA), UK GDPR / Swiss FADP, EU AI Act (Regulation (EU) 2024/1689) |
| **Legal Posture** | **Do Not Sign As-Is — Mandatory Redlines Required** |

---

## 1. Data Processing Addendum (DPA) Redlines

1. **Prohibition on Model Training & Secondary Use (GDPR Art. 28(3)(a)):**
   * *Vendor Draft Issue:* Allows processing to "improve, tune, or maintain platform services" without carving out foundation-model training or cross-customer analytics.
   * *Required Redline:* Restrict processing strictly to providing the contracted service to our organization on documented instructions. Explicitly prohibit using customer personal data, prompts, or outputs to train, fine-tune, or evaluate generalized or third-party AI/ML models.

2. **Subprocessor Notice, Objection Right & Flow-Down Liability (GDPR Art. 28(2) & 28(4)):**
   * *Vendor Draft Issue:* Provides passive web-page updates with no advance notice window and caps liability for subprocessor breaches.
   * *Required Redline:* Require at least 30 days' prior written notice (via email/subscription alert) before adding or replacing subprocessors, grant a meaningful right to object on reasonable data-protection grounds (with termination and pro-rata refund remedy if unresolved), and hold Bramwell fully liable for subprocessor performance under GDPR Art. 28(4).

3. **Data Deletion & Return Timelines (GDPR Art. 28(3)(g)):**
   * *Vendor Draft Issue:* Uses vague "within a commercially reasonable time" language for post-termination deletion.
   * *Required Redline:* Require deletion or return of all customer personal data within 30 calendar days of contract termination or expiration (and purge from encrypted backups within standard rotation cycles, capped at 90 days), supported by written certification of destruction.

4. **Breach Notification Window (GDPR Art. 33):**
   * *Vendor Draft Issue:* Requires notice "without undue delay" with no outer bound, jeopardizing our 72-hour supervisory authority notification window.
   * *Required Redline:* Require notification without undue delay and no later than **24 to 36 hours** after confirming a personal data breach affecting customer data, followed by rolling forensic updates as new facts emerge.

---

## 2. Transfer Impact Assessment (TIA) — US Data Transfers
* **Transfer Instruments:** EU Standard Contractual Clauses (SCCs) (Module Two: Controller-to-Processor), paired with the **UK International Data Transfer Addendum (IDTA)** and **Swiss FADP addendum** as applicable, plus a documented TIA. (Required because Bramwell lacks active EU-US Data Privacy Framework certification and to maintain a resilient fallback mechanism against ongoing legal challenges to US adequacy.)
* **Key Assessment Factors:**
  * Scope covers EU/EEA/UK employee HR and performance records hosted on US cloud infrastructure (`AWS us-east-1`).
  * Evaluates US surveillance exposure (FISA Section 702 / EO 12333) alongside supplementary technical and contractual safeguards: TLS 1.2+ encryption in transit, AES-256 encryption at rest, strict field-level data minimization, and binding **Zero Data Retention (ZDR)** commitments on third-party LLM inference endpoints.
  * **Condition:** Executed SCCs/IDTA and signed TIA approval are mandatory before any EU/EEA/UK employee record is synced.

---

## 3. EU AI Act & Automated Decision-Making Governance
* **Regulatory Classification:** Under **EU AI Act Annex III, Section 4(b)** (Regulation (EU) 2024/1689), AI systems used for promotion/termination decisions or monitoring and evaluating worker performance and behavior are classified as **High-Risk AI systems**. Because Bramwell profiles individual employees to generate attrition and performance scores, it is barred from claiming the **Article 6(3)** non-high-risk exception for narrow preparatory tools. Under **Article 113**, both Annex III high-risk obligations and **Article 50** transparency duties took effect on **August 2, 2026** (and are currently enforceable), alongside **GDPR Article 22** restrictions on automated profiling.
* **Mandatory Governance Controls:**
  * **Hard Block on Autonomous Decisions (GDPR Art. 22 & EU AI Act Art. 14):** Bramwell must **not** be used for automated hiring, termination, compensation changes, or unreviewed disciplinary actions. Attrition scores and feedback summaries serve strictly as *advisory inputs* reviewed by a trained HR manager alongside objective performance criteria.
  * **Transparency & Human Oversight:** Provide clear transparency notices to affected employees prior to rollout, train HR reviewers on probabilistic model limitations and automation bias, and strip unnecessary free-text medical, union, or special-category HR notes before API ingestion.
