from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ghosttrail.models import OperationPlan, action_from_mapping


class PlanValidationError(ValueError):
    """Raised when an operation plan is malformed or unsafe to process."""


def load_plan(path: Path) -> OperationPlan:
    """Load a synthetic operation plan from JSON.

    GhostTrail intentionally avoids live target interaction. The plan is a declared,
    authorized workflow that can be reviewed, simulated, and reported on locally.
    """

    if path.suffix.lower() != ".json":
        raise PlanValidationError("Only JSON plans are supported for predictable and auditable parsing.")

    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        raise PlanValidationError(f"Invalid JSON plan: {exc.msg}") from exc
    except OSError as exc:
        raise PlanValidationError(f"Unable to read plan: {exc}") from exc

    return plan_from_mapping(raw)


def plan_from_mapping(raw: dict[str, Any]) -> OperationPlan:
    required = ["name", "owner", "engagement_id", "authorization", "scope", "actions"]
    missing = [field for field in required if not raw.get(field)]
    if missing:
        raise PlanValidationError(f"Plan is missing required fields: {', '.join(missing)}")

    authorization = str(raw["authorization"]).strip()
    if len(authorization) < 20:
        raise PlanValidationError("Authorization statement must be explicit and at least 20 characters long.")
    if "authorized" not in authorization.lower():
        raise PlanValidationError("Authorization statement must explicitly include authorized use.")

    scope = tuple(str(item).strip() for item in raw["scope"] if str(item).strip())
    if not scope:
        raise PlanValidationError("Plan must include at least one authorized scope item.")

    actions_raw = raw["actions"]
    if not isinstance(actions_raw, list) or not actions_raw:
        raise PlanValidationError("Plan must include at least one action.")

    try:
        actions = tuple(action_from_mapping(item) for item in actions_raw)
    except (TypeError, ValueError) as exc:
        raise PlanValidationError(str(exc)) from exc

    duplicate_ids = _duplicates(action.id for action in actions)
    if duplicate_ids:
        raise PlanValidationError(f"Action IDs must be unique. Duplicates: {', '.join(duplicate_ids)}")

    scope_set = {item.lower() for item in scope}
    out_of_scope = [action.id for action in actions if action.authorized_scope.lower() not in scope_set]
    if out_of_scope:
        raise PlanValidationError(
            f"Each action must map to a declared scope item. Out-of-scope action IDs: {', '.join(out_of_scope)}"
        )

    return OperationPlan(
        name=str(raw["name"]).strip(),
        owner=str(raw["owner"]).strip(),
        engagement_id=str(raw["engagement_id"]).strip(),
        authorization=authorization,
        scope=scope,
        actions=actions,
    )


def _duplicates(values: Any) -> list[str]:
    seen: set[str] = set()
    repeated: list[str] = []
    for value in values:
        if value in seen and value not in repeated:
            repeated.append(value)
        seen.add(value)
    return repeated
