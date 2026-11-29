"""V1.3 project rework accounting. Review feedback is not new research evidence."""
import copy
import datetime as dt
from policy import validate


GRAPH = {"journeys": [], "ia": ["journeys"], "concepts": ["ia"], "prototype": ["concepts"], "validation": ["prototype"]}


def affected(stage):
    if stage not in GRAPH:
        raise ValueError("Unknown stage")
    result = [stage]
    for k, deps in GRAPH.items():
        if k not in result and any(x in result for x in deps):
            result.append(k)
    return result


def initial(now=None):
    return {"started_at": now or dt.datetime.now(dt.timezone.utc).isoformat(), "events": [],
            "revisions": {}, "total_rework": 0, "tool_calls": 0, "stagnant_cycles": 0,
            "decision_ids": {k: k for k in GRAPH},
            "artifact_versions": {k: 1 for k in GRAPH}, "terminal": False}


def apply(policy, state, event, now=None, allow_demo=False):
    validate(policy, approved=True, allow_demo=allow_demo)
    s = copy.deepcopy(state)
    if any(not isinstance(event.get(k), str) or not event[k].strip() for k in ("id", "reason", "decision_id")):
        raise ValueError("Events need id and reason")
    target = event.get("stage")
    path = affected(target)
    if event["decision_id"] != s.get("decision_ids", {}).get(target):
        raise ValueError("Event decision_id must match the current stage decision")
    version = event.get("artifact_version")
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise ValueError("Artifact version must be a positive integer")
    if "human_override" in event and not isinstance(event["human_override"], bool):
        raise ValueError("human_override must be a boolean")
    if event.get("human_override") and not event.get("override_by"):
        raise ValueError("Human override needs named provenance in override_by")
    if "contradiction" in event and (not isinstance(event["contradiction"], str) or not event["contradiction"].strip()):
        raise ValueError("contradiction must describe a concrete inconsistency")
    if event.get("risk") not in ("low", "material", "high", "unknown") or event.get("constraints") not in ("clear", "violated", "unknown"):
        raise ValueError("Event must explicitly report risk and constraint status")
    if any(e["id"] == event["id"] for e in s["events"]):
        return {"action": "IGNORE", "reason": "Duplicate event", "state": s, "stale_stages": []}
    if s["terminal"]:
        action = "STOP" if event["risk"] == "low" and event["constraints"] == "clear" and s.get("terminal_action") != "ESCALATE" else "ESCALATE"
        return {"action": action, "reason": "Budget terminal; new human-approved project budget required", "state": s, "stale_stages": [], "rework_units": 0}
    if event.get("artifact_version") != s["artifact_versions"][target]:
        return {"action": "IGNORE", "reason": "Feedback targets an outdated artifact", "state": s, "stale_stages": []}
    now_dt = dt.datetime.fromisoformat(now or dt.datetime.now(dt.timezone.utc).isoformat())
    elapsed = (now_dt - dt.datetime.fromisoformat(s["started_at"])).total_seconds() / 60
    calls = event.get("tool_calls_since_last", 0)
    if isinstance(calls, bool) or not isinstance(calls, int) or calls < 0 or elapsed < 0:
        raise ValueError("Invalid runtime accounting")
    s["tool_calls"] += calls
    b = policy["budgets"]
    count = s["revisions"].get(target, 0)
    budget_hit = (count >= b["per_decision"] or s["total_rework"] + len(path) > b["total_rework"]
                  or elapsed >= b["max_minutes"] or s["tool_calls"] >= b["max_tool_calls"])
    evidence = event.get("new_evidence", [])
    if not isinstance(evidence, list):
        raise ValueError("new_evidence must be an array")
    if any(not isinstance(e, dict) or not all(e.get(k) for k in ("id", "kind", "locator", "claim")) for e in evidence):
        raise ValueError("New evidence needs ID, kind, locator and claim")
    if any(e["kind"] not in ("observed", "reported", "org_document", "inferred", "hypothesis") for e in evidence):
        raise ValueError("Invalid new evidence type")
    meaningful = any(e["kind"] in ("observed", "reported", "org_document") for e in evidence)
    meaningful = meaningful or bool(event.get("contradiction")) or bool(event.get("human_override"))
    s["stagnant_cycles"] = 0 if meaningful else s["stagnant_cycles"] + 1
    if budget_hit or s["stagnant_cycles"] >= b["max_stagnant_cycles"]:
        action = "STOP" if event.get("risk") == "low" and event.get("constraints") == "clear" else "ESCALATE"
        reason = "Configured execution/rework/stagnation budget exhausted; result remains provisional"
        s["terminal"] = True
        s["terminal_action"] = action
        path = []
    elif event.get("risk") != "low" or event.get("constraints") != "clear":
        action, reason, path = "ESCALATE", "Risk or binding constraints require human review", []
    elif not meaningful:
        action, reason, path = "VALIDATE", "Seek a discriminating test; review notes alone are not user evidence", []
    else:
        action, reason = "REVISIT", "Reopen target and only its dependent artifacts"
        s["total_rework"] += len(path)
        s["revisions"][target] = count + 1
        for stage in path:
            s["artifact_versions"][stage] += 1
    s["events"].append({**copy.deepcopy(event), "action": action, "affected": path, "at": now_dt.isoformat()})
    return {"action": action, "reason": reason, "state": s, "stale_stages": path,
            "rework_units": len(path), "elapsed_minutes": elapsed}
