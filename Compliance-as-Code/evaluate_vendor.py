#!/usr/bin/env python3
"""
Enterprise TPRM & AI Compliance Policy Evaluator
Evaluates vendor evidence manifests against tprm_ai_governance_policy.yaml
and emits deterministic gating verdicts mapped to regulatory citations.
"""

from pathlib import Path
import sys

try:
    import yaml
except ImportError:
    sys.exit("Missing dependency: install PyYAML (`pip install pyyaml`) before running.")


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_POLICY = BASE_DIR / "tprm_ai_governance_policy.yaml"


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def compute_composite_score(scores: dict, weights: dict) -> float:
    return round(sum(scores[domain] * weight for domain, weight in weights.items()), 2)


def classify_tier(score: float, tiers: dict) -> str:
    if score >= tiers["tier_1_critical"]["min_score"]:
        return "TIER_1_CRITICAL"
    if score >= tiers["tier_2_high"]["min_score"]:
        return "TIER_2_HIGH"
    if score >= tiers["tier_3_moderate"]["min_score"]:
        return "TIER_3_MODERATE"
    return "TIER_4_LOW"


def classify_risk_band(score: float, tiers: dict) -> str:
    if score >= tiers["tier_1_critical"]["min_score"]:
        return "CRITICAL"
    if score >= tiers["tier_2_high"]["min_score"]:
        return "HIGH"
    if score >= tiers["tier_3_moderate"]["min_score"]:
        return "MEDIUM"
    return "LOW"


def evaluate_manifest(policy: dict, manifest: dict) -> dict:
    failures = []
    profile = manifest["vendor_profile"]
    ev = manifest["evidence_posture"]
    weights = policy["risk_tiering"]["domain_weights"]
    tiers = policy["risk_tiering"]["tiers"]

    inherent_score = compute_composite_score(manifest["inherent_risk_scores"], weights)
    tier = classify_tier(inherent_score, tiers)

    # 1. Tier 1 Assurance, ISO 27001 SoA Scope & Pen-Test Gates
    if tier == "TIER_1_CRITICAL":
        assurance = ev["assurance"]
        if not assurance.get("soc2_type2_with_bridge"):
            failures.append(("ASSURANCE-01", "SOC 2 Type II report with management bridge letter missing"))
        if not assurance.get("iso27001_soa_covers_llm_pipeline"):
            failures.append(("ASSURANCE-02", "ISO/IEC 27001:2022 Statement of Applicability (SoA) excludes third-party LLM pipeline"))
        if not assurance.get("pentest_bola_retest_verified"):
            failures.append(("SEC-04", "Unverified closure of medium-severity API BOLA pen-test finding"))

    # 2. Baseline Application, Cryptography, Isolation & Audit Controls
    app = ev["application_controls"]
    app_rules = policy["baseline_application_guardrails"]
    if app_rules["access_control"]["require_sso"] and not app.get("sso_enabled"):
        failures.append(("IAM-01", "Enterprise SAML/OIDC Single Sign-On (SSO) not enabled"))
    if app.get("session_timeout_minutes", 999) > app_rules["access_control"]["session_timeout_minutes_max"]:
        failures.append(("IAM-02", "Session timeout exceeds 30-minute maximum"))
    if not app.get("object_level_authz_enforced"):
        failures.append(("SEC-04", "Object-level authorization (IDOR/BOLA prevention) not verified"))
    if not app.get("granular_rbac_admin_hr_separation"):
        failures.append(("SEC-03", "Missing granular RBAC separation between HR users and platform admins"))
    if app.get("encryption_at_rest") != app_rules["cryptography_and_isolation"]["encryption_at_rest"]:
        failures.append(("CRYPTO-01", "Storage encryption at rest does not meet AES-256 baseline"))
    if not app.get("logical_tenant_isolation"):
        failures.append(("ISO-01", "Logical multi-tenant database isolation not verified"))
    if app.get("audit_retention_days", 0) < app_rules["audit_logging"]["audit_retention_days_min"]:
        failures.append(("LOG-01", "Audit log retention below 365-day minimum"))
    if not app.get("immutable_logs"):
        failures.append(("LOG-02", "Immutable audit log storage not enforced"))
    if not app.get("log_sensitive_profile_views_and_exports"):
        failures.append(("SEC-03", "Immutable audit logging missing for profile views and score exports"))

    # 3. HRIS & IAM Integration Gates
    iam = ev["hris_iam"]
    iam_rules = policy["hris_and_iam_integration_gates"]
    rot_days = iam.get("oauth_secret_rotation_days")
    if rot_days is None or rot_days > iam_rules["oauth_secret_rotation_days_max"]:
        failures.append(("SEC-02", "OAuth client secret rotation exceeds 90-day maximum"))
    rev_hours = iam.get("termination_revocation_sla_hours")
    if rev_hours is None or rev_hours > iam_rules["termination_revocation_sla_hours_max"]:
        failures.append(("SEC-02", "Missing binding 24-hour credential/tenant revocation SLA on termination"))
    if not iam.get("least_privilege_field_allowlist"):
        failures.append(("SEC-02", "Workday HRIS integration lacks least-privilege attribute allowlist"))
    if iam.get("ingests_raw_payroll_or_special_category"):
        failures.append(("GDPR Art. 5(1)(c) & Art. 9", "HRIS sync ingests prohibited raw payroll or special-category data"))

    # 4. Fourth-Party LLM Subprocessor & ZDR Gates
    llm = ev["fourth_party_llm"]
    if not llm.get("named_legal_entity_disclosed"):
        failures.append(("SEC-01", "Fourth-party US LLM inference provider legal entity undisclosed"))
    if not llm.get("contractual_zero_data_retention") or not llm.get("zero_inference_training_lock"):
        failures.append(("SEC-01 / GDPR Art. 28(3)(a)", "Missing binding Zero Data Retention (ZDR) and non-training lock on LLM endpoint"))

    # 5. GDPR DPA & Cross-Border Transfer Gates
    dpa = ev["privacy_dpa"]
    dpa_rules = policy["privacy_and_cross_border_transfers"]["dpa_redlines"]
    if not dpa.get("prohibit_customer_data_model_training"):
        failures.append(("GDPR Art. 28(3)(a)", "DPA permits customer data usage for model training/improvement"))
    if dpa.get("subprocessor_advance_notice_days", 0) < dpa_rules["subprocessor_advance_notice_days_min"]:
        failures.append(("GDPR Art. 28(2)", "Subprocessor advance notice period below 30-day minimum"))
    if not dpa.get("subprocessor_objection_and_refund_right"):
        failures.append(("GDPR Art. 28(2)", "DPA lacks subprocessor objection and pro-rata refund termination right"))
    if not dpa.get("subprocessor_flow_down_liability"):
        failures.append(("GDPR Art. 28(4)", "DPA lacks full flow-down subprocessor liability clause"))
    if dpa.get("post_termination_deletion_days", 999) > dpa_rules["post_termination_deletion_days_max"]:
        failures.append(("GDPR Art. 28(3)(g)", "Post-termination data deletion exceeds 30-day ceiling"))
    if dpa.get("encrypted_backup_purge_days", 999) > dpa_rules["encrypted_backup_purge_days_max"]:
        failures.append(("GDPR Art. 28(3)(g)", "Encrypted backup purge window exceeds 90-day ceiling"))
    if dpa.get("breach_notification_hours", 999) > dpa_rules["breach_notification_hours_max"]:
        failures.append(("GDPR Art. 33", "Vendor breach notification window exceeds 36-hour ceiling"))

    transfers = ev["transfers"]
    subjects = profile["data_subjects"]
    if profile["hosting_region"] not in policy["privacy_and_cross_border_transfers"]["international_transfers"]["sovereign_eu_regions"]:
        if subjects.get("eu_eea_employees", 0) > 0 and (
            not transfers.get("eu_sccs_module_2_executed") or not transfers.get("signed_tia_completed")
        ):
            failures.append(("GDPR Art. 46(2)(c)", "EU/EEA employee transfer to US lacks executed EU SCCs (Module 2) and signed TIA"))
        if subjects.get("uk_employees", 0) > 0 and not transfers.get("uk_idta_executed"):
            failures.append(("UK GDPR", "UK employee transfer lacks executed UK International Data Transfer Addendum (IDTA)"))
        if subjects.get("swiss_employees", 0) > 0 and not transfers.get("swiss_fadp_executed"):
            failures.append(("Swiss FADP", "Swiss employee transfer lacks Swiss FADP addendum"))

    # 6. EU AI Act Annex III & Automated Decision Gates
    ai_case = profile["ai_use_case"]
    ai_rule = policy["eu_ai_act_and_automated_decision_gates"]["high_risk_employment_rule"]
    ai_gov = ev["ai_governance"]
    if ai_case["domain"] == ai_rule["trigger_domain"] and ai_case["capability"] == ai_rule["trigger_capability"]:
        if ai_case.get("claims_article_6_3_exemption"):
            failures.append(("EU AI Act Art. 6(3) & Annex III Sec. 4(b)", "Individual employee profiling is automatically High-Risk; Art. 6(3) exemption invalid"))
        if not ai_gov.get("solely_automated_decisions_prohibited"):
            failures.append(("GDPR Art. 22 & EU AI Act Art. 14", "Missing contractual/SOP prohibition on solely automated employment decisions"))
        if not ai_gov.get("human_in_the_loop_hr_sop"):
            failures.append(("EU AI Act Art. 14", "Mandatory human-in-the-loop oversight SOP not established"))
        if not ai_gov.get("worker_transparency_notice"):
            failures.append(("EU AI Act Art. 50 & Art. 26(7)", "Mandatory worker/representative transparency notice not prepared"))

    # 7. Customer CUEC Verification & Final Verdict
    required_cuecs = set(iam_rules["customer_cuecs_required"])
    confirmed_cuecs = set(ev.get("customer_cuecs_confirmed", []))
    missing_cuecs = sorted(required_cuecs - confirmed_cuecs)

    residual_scores = manifest.get("residual_risk_scores")
    residual_score = compute_composite_score(residual_scores, weights) if residual_scores else None
    residual_band = classify_risk_band(residual_score, tiers) if residual_score is not None else None

    if failures:
        verdict = "BLOCKED_HARD_GATES_FAILED"
    elif missing_cuecs:
        verdict = "HOLD_PENDING_INTERNAL_CUECS"
    else:
        verdict = "CONDITIONAL_APPROVAL"

    return {
        "vendor": profile["vendor_name"],
        "review_id": profile["review_id"],
        "stage": profile["stage"],
        "inherent_score": inherent_score,
        "tier": tier,
        "residual_score": residual_score,
        "residual_band": residual_band,
        "verdict": verdict,
        "failed_gates": failures,
        "missing_cuecs": missing_cuecs,
    }


def print_report(result: dict) -> None:
    print("=" * 72)
    print(f"VENDOR: {result['vendor']} ({result['review_id']}) | STAGE: {result['stage']}")
    print(f"INHERENT RISK: {result['inherent_score']} / 5.0 ({result['tier']})")
    if result["residual_score"] is not None:
        print(f"RESIDUAL RISK: {result['residual_score']} / 5.0 ({result['residual_band']})")
    print(f"DECISION VERDICT: {result['verdict']}")
    print("-" * 72)
    if result["failed_gates"]:
        print(f"FAILED GATES ({len(result['failed_gates'])}):")
        for code, msg in result["failed_gates"]:
            print(f"  [FAIL] {code}: {msg}")
    else:
        print("FAILED GATES: 0 (All vendor security, legal, and AI Act gates satisfied)")
    if result["missing_cuecs"]:
        print("MISSING INTERNAL CUECs:")
        for cuec in result["missing_cuecs"]:
            print(f"  [PENDING] {cuec}")
    print("=" * 72 + "\n")


if __name__ == "__main__":
    policy_data = load_yaml(DEFAULT_POLICY)
    targets = (
        [Path(arg) for arg in sys.argv[1:]]
        if len(sys.argv) > 1
        else [BASE_DIR / "bramwell_initial.yaml", BASE_DIR / "bramwell_remediated.yaml"]
    )
    for manifest_path in targets:
        report = evaluate_manifest(policy_data, load_yaml(manifest_path))
        print_report(report)
