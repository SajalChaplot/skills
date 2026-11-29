"""Render a self-contained clickable state-machine prototype from an authored spec."""
import json
from pathlib import Path
from policy import unique

ROOT = Path(__file__).resolve().parent.parent


def validate_spec(spec):
    ids = unique(spec.get("screens"), "prototype screens")
    if spec.get("start") not in ids:
        raise ValueError("Prototype start must resolve")
    if spec.get("layout") not in ("guided", "workspace", "timeline", "board"):
        raise ValueError("Unknown interaction layout")
    states = {s.get("state") for s in spec["screens"]}
    if not {"primary", "loading", "empty", "error", "success"}.issubset(states):
        raise ValueError("Prototype must cover primary, loading, empty, error and success states")
    graph = {}
    for screen in spec["screens"]:
        if not screen.get("title") or not screen.get("body"):
            raise ValueError("Every screen needs meaningful title and body")
        field_ids = unique(screen.get("fields", []), "fields")
        for f in screen.get("fields", []):
            if f.get("type") not in ("text", "email", "date") or not f.get("label"):
                raise ValueError("Fields need supported types and labels")
        actions = screen.get("actions", [])
        if not actions:
            raise ValueError("Every screen needs an action, including recovery from errors")
        for a in actions:
            if a.get("target") not in ids or not a.get("label") or a.get("kind") not in ("submit", "navigate", "reset"):
                raise ValueError("Prototype action needs label, kind and resolving target")
        if screen.get("auto_target") and screen["auto_target"] not in ids:
            raise ValueError("Loading auto_target must resolve")
        graph[screen["id"]] = [a["target"] for a in actions] + ([screen["auto_target"]] if screen.get("auto_target") else [])
    reached, todo = set(), [spec["start"]]
    while todo:
        k = todo.pop()
        if k not in reached:
            reached.add(k)
            todo += graph[k]
    if ids - reached:
        raise ValueError("Unreachable prototype states: " + ", ".join(sorted(ids - reached)))
    return spec


def render(spec):
    validate_spec(spec)
    data = json.dumps(spec, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return (ROOT / "web/prototype-template.html").read_text(encoding="utf-8").replace("__PROTOTYPE_DATA__", data)
