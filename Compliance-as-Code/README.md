# Compliance-as-Code: Deterministic TPRM & AI Governance Engine

Machine-readable policy guardrails and a Python evaluation engine translating **EU AI Act (Reg. 2024/1689)**, **GDPR**, **SOC 2 Type II**, and **ISO/IEC 27001:2022** obligations into automated vendor onboarding gates.

---

## 1. Architecture & File Index

| File | Role |
| :--- | :--- |
| [`tprm_ai_governance_policy.yaml`](./tprm_ai_governance_policy.yaml) | **Declarative Policy (`v2.0.0`):** Defines 5-domain risk weights, Tier 1–4 thresholds, baseline security/IAM rules, GDPR Art. 28/33/46 redlines, fourth-party LLM Zero Data Retention (ZDR) locks, and EU AI Act Annex III / Art. 6(3) rules. |
| [`evaluate_vendor.py`](./evaluate_vendor.py) | **Policy Evaluation Engine:** Parses vendor evidence manifests against `tprm_ai_governance_policy.yaml`, computes weighted inherent/residual risk scores, verifies internal Complementary User Entity Controls (CUECs), and emits a deterministic decision verdict (`BLOCKED_HARD_GATES_FAILED`, `HOLD_PENDING_INTERNAL_CUECS`, or `CONDITIONAL_APPROVAL`). |
| [`bramwell_initial.yaml`](./bramwell_initial.yaml) | **Pre-Remediation Test Case (`TPRM-2026-041`):** Models Bramwell People Analytics at initial intake (`4.0 / 5.0` Tier 1 Critical), triggering **24 failed security, privacy, and EU AI Act assertions**. |
| [`bramwell_remediated.yaml`](./bramwell_remediated.yaml) | **Post-Remediation Test Case (`TPRM-2026-041`):** Models Bramwell after the 30-day cure window and internal CUEC sign-off, reducing composite risk to `2.2 / 5.0` (`MEDIUM`) and passing all gates (`CONDITIONAL_APPROVAL`). |

---

## 2. Execution

Requires Python 3.9+ and `PyYAML`:

```bash
pip install pyyaml
python Compliance-as-Code/evaluate_vendor.py
```

To evaluate a custom vendor manifest:

```bash
python Compliance-as-Code/evaluate_vendor.py path/to/vendor_manifest.yaml
```
