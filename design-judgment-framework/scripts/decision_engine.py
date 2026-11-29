#!/usr/bin/env python3
"""Evidence-aware comparisons with context-specific many-to-many principle mapping."""
import argparse
import copy
from policy import validate, digest, number, unique, project_policy, read, write
from evaluate import autonomy_gate


def evaluate(policy, case, allow_demo=False):
    validate(policy, approved=True, allow_demo=allow_demo)
    p = project_policy(policy, case.get("weight_overrides", {}))
    context = case.get("context")
    if not isinstance(context, str) or not context:
        raise ValueError("Decision context is required")
    principles = [x for x in p["principles"] if "*" in x["contexts"] or context in x["contexts"]]
    if not principles:
        raise ValueError("No approved principle applies in this context; propose a policy amendment")
    weights = {x["id"]: x["weight"] for x in p["parameters"]}
    unserved = [k for k, v in weights.items() if v and not any(x["parameters"].get(k, 0) for x in principles)]
    if unserved:
        raise ValueError("Active parameters lack contextual principle mappings: " + ", ".join(unserved))
    strength = {x["id"]: sum(weights[k] * v for k, v in x["parameters"].items()) for x in principles}
    if not sum(strength.values()):
        raise ValueError("Applicable principles have zero priority")
    options = case.get("options")
    unique(options, "options")
    if not options:
        raise ValueError("No alternatives")
    evidence = case.get("evidence", [])
    eids = unique(evidence, "decision evidence")
    for e in evidence:
        if not all(e.get(k) for k in ("claim", "kind", "locator", "limitations", "recorded_at")):
            raise ValueError("Decision evidence needs claim, kind, locator, limitations and date")
        if e["kind"] not in ("observed", "reported", "inferred", "hypothesis", "org_document"):
            raise ValueError("Invalid evidence kind")
    constraint_ids = {c["id"] for c in p["constraints"]}
    required_steps = case.get("required_steps", [])
    eligible, rejected, trace = [], [], []
    for o in options:
        for key in ("name", "rationale", "tradeoffs", "assumptions", "reconsider_when"):
            if key not in o:
                raise ValueError(f"Option needs {key}")
        checks = o.get("constraint_checks", {})
        if set(checks) != constraint_ids:
            raise ValueError("Each option must explicitly check every binding constraint")
        reasons = []
        for key, c in checks.items():
            if c.get("status") not in ("pass", "fail", "unknown") or not c.get("rationale"):
                raise ValueError("Constraint check needs pass/fail/unknown and rationale")
            if c["status"] != "pass":
                reasons.append(f"{key}: {c['status']} — {c['rationale']}")
        steps = o.get("steps", [])
        pos = [steps.index(x) if x in steps else -1 for x in required_steps]
        if -1 in pos or pos != sorted(set(pos)):
            reasons.append("Locked journey steps are missing or reordered")
        fits = o.get("principle_fits", {})
        if set(fits) != {x["id"] for x in principles}:
            raise ValueError("Every applicable principle needs one fit estimate; unknown IDs rejected")
        for k, f in fits.items():
            number(f.get("score"), 0, 5, "principle fit")
            if not f.get("rationale") or not isinstance(f.get("evidence_ids"), list) or set(f["evidence_ids"]) - eids:
                raise ValueError("Fit needs rationale and resolving evidence_ids; empty means unsupported")
        assessment = copy.deepcopy(o.get("assessment", {}))
        for key in ("evidence_confidence", "risk"):
            number(assessment.get(key), 0, 1, key)
        if not assessment.get("confidence_rationale") or not assessment.get("risk_rationale"):
            raise ValueError("Risk and confidence need separate evidence-based rationale")
        for key in ("reversible", "action_requires_approval"):
            if not isinstance(assessment.get(key), bool):
                raise ValueError(f"{key} must be explicit boolean")
        refs = set().union(*(set(f["evidence_ids"]) for f in fits.values()))
        supporting = [e for e in evidence if e["id"] in refs]
        warnings = []
        if not supporting or all(e["kind"] == "hypothesis" for e in supporting):
            assessment["evidence_confidence"] = min(.3 if supporting else 0, assessment["evidence_confidence"])
            warnings.append("Confidence capped: only hypotheses or no supporting evidence")
        elif all(e["kind"] in ("inferred", "hypothesis") for e in supporting):
            assessment["evidence_confidence"] = min(.5, assessment["evidence_confidence"])
            warnings.append("Confidence capped: inference is not observed user outcome")
        assessment["hard_constraint_violations"] = [k for k, c in checks.items() if c["status"] == "fail"]
        assessment["unknown_constraints"] = [k for k, c in checks.items() if c["status"] == "unknown"]
        gate, reason = autonomy_gate(assessment, p["autonomy_initiative"])
        if assessment["risk"] > p["governance"]["risk_ceiling"] and gate not in ("blocked", "human_approval_required"):
            gate, reason = "human_review", "Risk exceeds approved organization ceiling"
        if assessment["evidence_confidence"] < p["governance"]["minimum_confidence"] and gate == "low_risk_autonomous_proposal":
            gate, reason = "prototype_and_validate", "Below organization evidence threshold"
        score = round(20 * sum(strength[k] * fits[k]["score"] for k in strength) / sum(strength.values()), 3)
        item = {"id": o["id"], "name": o["name"], "score": score, "gate": gate, "gate_reason": reason,
                "assessment": assessment, "warnings": warnings, "rationale": o["rationale"],
                "tradeoffs": o["tradeoffs"], "assumptions": o["assumptions"], "reconsider_when": o["reconsider_when"],
                "principle_trace": [{"principle_id": x["id"], "rule": x["rule"], "parameters": x["parameters"],
                                     "parameter_weights": {k: weights[k] for k in x["parameters"]},
                                     "priority": strength[x["id"]], "policy_source_ids": x["source_ids"],
                                     "fit": fits[x["id"]]} for x in principles]}
        trace.append(item)
        if reasons:
            rejected.append({"id": o["id"], "reasons": reasons})
        else:
            eligible.append(item)
    eligible.sort(key=lambda x: (-x["score"], x["id"]))
    top = eligible[0] if eligible else None
    shifts = []
    for axis in weights:
        for delta in (-10, 10):
            w = dict(weights)
            w[axis] = max(0, min(100, w[axis] + delta))
            st = {x["id"]: sum(w[k] * v for k, v in x["parameters"].items()) for x in principles}
            if not sum(st.values()):
                continue
            ranked = sorted(eligible, key=lambda o: (-sum(st[k] * next(t["fit"]["score"] for t in o["principle_trace"] if t["principle_id"] == k) for k in st), o["id"]))
            if top and ranked[0]["id"] != top["id"]:
                shifts.append({"parameter": axis, "from": weights[axis], "to": w[axis], "winner": ranked[0]["id"]})
    gate = top["gate"] if top else "blocked"
    autonomous = p["collaboration"] == "autonomous" and gate in ("low_risk_autonomous_proposal", "prototype_and_validate")
    return {"schema_version": "1.3", "decision_id": case["id"], "context": context,
            "policy": {"id": policy["id"], "version": policy["version"], "digest": digest(policy)},
            "weights_used": weights, "project_overrides": case.get("weight_overrides", {}),
            "ranked_options": eligible, "disqualified_options": rejected, "all_option_traces": trace,
            "preferred_option": top["id"] if top else None, "gate": gate,
            "selection_status": "agent_selected" if autonomous else "requires_review",
            "may_continue": autonomous, "evidence": evidence,
            "why_others_lost": [{"id": x["id"], "reason": "Lower estimated fit under approved priorities; see trade-offs", "tradeoffs": x["tradeoffs"]} for x in eligible[1:]] + rejected,
            "near_tie": len(eligible) > 1 and eligible[0]["score"] - eligible[1]["score"] < 5,
            "preference_sensitive": bool(shifts), "sensitivity_changes": shifts,
            "limitations": "Scores and numeric confidence are inspectable heuristics, not measured outcomes or calibrated probabilities. This never authorizes publication or production changes."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--policy", required=True)
    p.add_argument("--case", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    write(args.out, evaluate(read(args.policy), read(args.case)))


if __name__ == "__main__":
    main()
