"""Validate state integrity. This is not product verification."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def validate(state, root=ROOT):
    errors = []
    if state.get("version") != 1:
        errors.append("Unsupported state version")
    milestones = state.get("milestones", [])
    ids = [m.get("id") for m in milestones]
    if len(ids) != len(set(ids)) or not ids:
        errors.append("Invalid milestone IDs")
    if state.get("current") not in ids:
        errors.append("Current milestone missing")
    if not state.get("next"):
        errors.append("Next action missing")
    earlier_complete = True
    for m in milestones:
        if m.get("status") not in {"pending", "active", "review", "blocked", "passed"}:
            errors.append(f"{m.get('id')}: invalid status")
        if m.get("status") == "passed":
            a = m.get("approval") or {}
            if not all(a.get(k) for k in ("by", "date", "decision")) or a.get("decision") != "approved":
                errors.append(f"{m.get('id')}: approval required")
            if not m.get("evidence"):
                errors.append(f"{m.get('id')}: evidence required")
            if not earlier_complete:
                errors.append(f"{m.get('id')}: preceding gate not passed")
        else:
            earlier_complete = False
        for e in m.get("evidence", []):
            if not all(e.get(k) for k in ("command", "result", "date", "reference")):
                errors.append(f"{m.get('id')}: incomplete evidence")
    for d in state.get("documents", []):
        path = (root / d["path"]).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            errors.append(f"Invalid document: {d['path']}")
    return errors

def load():
    return json.loads((ROOT / "engineering/state.json").read_text())

if __name__ == "__main__":
    errors = validate(load())
    if errors:
        raise SystemExit("\n".join(errors))
    print("Engineering state is structurally valid; approvals and evidence are not independently authenticated.")
