from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class ActionType(str, Enum):
    RECON = "recon"
    WEB_REVIEW = "web_review"
    IDENTITY_REVIEW = "identity_review"
    CLOUD_REVIEW = "cloud_review"
    SECRET_REVIEW = "secret_review"
    REPORTING = "reporting"


class Severity(str, Enum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True)
class DetectionHint:
    name: str
    signal: str
    log_source: str
    confidence: str = "medium"


@dataclass(frozen=True)
class OperationAction:
    id: str
    title: str
    action_type: ActionType
    description: str
    authorized_scope: str
    expected_signal: str
    risk: Severity = Severity.LOW
    tags: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class OperationPlan:
    name: str
    owner: str
    engagement_id: str
    authorization: str
    scope: tuple[str, ...]
    actions: tuple[OperationAction, ...]


@dataclass(frozen=True)
class TimelineEvent:
    sequence: int
    action: OperationAction
    detection_hints: tuple[DetectionHint, ...]
    coverage_score: int
    notes: tuple[str, ...]


@dataclass(frozen=True)
class SimulationResult:
    plan: OperationPlan
    events: tuple[TimelineEvent, ...]
    overall_score: int
    detection_rate: int
    high_risk_actions: int
    gaps: tuple[str, ...]


def action_from_mapping(raw: dict[str, Any]) -> OperationAction:
    required = ["id", "title", "type", "description", "authorized_scope", "expected_signal"]
    missing = [field for field in required if not raw.get(field)]
    if missing:
        raise ValueError(f"Action is missing required fields: {', '.join(missing)}")

    try:
        action_type = ActionType(raw["type"])
    except ValueError as exc:
        allowed = ", ".join(item.value for item in ActionType)
        raise ValueError(f"Unsupported action type '{raw['type']}'. Allowed: {allowed}") from exc

    risk_value = raw.get("risk", Severity.LOW.value)
    try:
        risk = Severity(risk_value)
    except ValueError as exc:
        allowed = ", ".join(item.value for item in Severity)
        raise ValueError(f"Unsupported risk '{risk_value}'. Allowed: {allowed}") from exc

    tags = tuple(str(tag).strip() for tag in raw.get("tags", []) if str(tag).strip())
    return OperationAction(
        id=str(raw["id"]).strip(),
        title=str(raw["title"]).strip(),
        action_type=action_type,
        description=str(raw["description"]).strip(),
        authorized_scope=str(raw["authorized_scope"]).strip(),
        expected_signal=str(raw["expected_signal"]).strip(),
        risk=risk,
        tags=tags,
    )
