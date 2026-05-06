from __future__ import annotations

from ghosttrail.models import ActionType, DetectionHint, OperationAction, OperationPlan, Severity, SimulationResult, TimelineEvent

DETECTION_LIBRARY: dict[ActionType, tuple[DetectionHint, ...]] = {
    ActionType.RECON: (
        DetectionHint("Passive asset inventory delta", "New domains, hosts, or service metadata added to inventory", "ASM / inventory"),
        DetectionHint("DNS visibility review", "Resolver queries and passive DNS changes reviewed for anomalies", "DNS telemetry"),
    ),
    ActionType.WEB_REVIEW: (
        DetectionHint("HTTP route observation", "Expected assessment traffic to declared routes", "Web access logs"),
        DetectionHint("Application control validation", "Benign probe patterns matched against WAF and app logs", "WAF / application logs"),
    ),
    ActionType.IDENTITY_REVIEW: (
        DetectionHint("Identity policy drift", "Permission or group review findings mapped to identity controls", "IAM / IdP audit logs"),
        DetectionHint("Privileged access checkpoint", "Admin role exposure reviewed without authentication attempts", "Identity governance"),
    ),
    ActionType.CLOUD_REVIEW: (
        DetectionHint("Cloud exposure review", "Public resource metadata compared with approved baseline", "Cloud control plane logs"),
        DetectionHint("Trust path review", "Identity-to-resource relationships mapped for defensive validation", "Cloud IAM graph"),
    ),
    ActionType.SECRET_REVIEW: (
        DetectionHint("Synthetic secret canary", "Known-safe dummy token pattern appears only in test fixtures", "Code scanning / DLP"),
        DetectionHint("Entropy review", "High-entropy strings classified as synthetic, redacted, or approved", "Repository scanning"),
    ),
    ActionType.REPORTING: (
        DetectionHint("Evidence package", "Findings, assumptions, and limitations captured for stakeholders", "Report archive"),
        DetectionHint("Remediation handoff", "Control owners receive prioritized action items", "Ticketing / GRC"),
    ),
}

RISK_WEIGHTS = {
    Severity.INFO: 5,
    Severity.LOW: 10,
    Severity.MEDIUM: 18,
    Severity.HIGH: 28,
}


def simulate(plan: OperationPlan) -> SimulationResult:
    events = tuple(_event_for_action(index + 1, action) for index, action in enumerate(plan.actions))
    overall_score = round(sum(event.coverage_score for event in events) / len(events))
    detected_ready = sum(1 for event in events if event.coverage_score >= 75)
    detection_rate = round((detected_ready / len(events)) * 100)
    high_risk_actions = sum(1 for action in plan.actions if action.risk is Severity.HIGH)
    gaps = tuple(_coverage_gap(event) for event in events if event.coverage_score < 75)
    return SimulationResult(
        plan=plan,
        events=events,
        overall_score=overall_score,
        detection_rate=detection_rate,
        high_risk_actions=high_risk_actions,
        gaps=gaps,
    )


def _event_for_action(sequence: int, action: OperationAction) -> TimelineEvent:
    hints = DETECTION_LIBRARY[action.action_type]
    base = 88 - RISK_WEIGHTS[action.risk]
    tag_bonus = min(len(action.tags) * 3, 9)
    scope_bonus = 5 if action.authorized_scope else 0
    signal_bonus = 8 if len(action.expected_signal) >= 20 else 0
    score = max(35, min(98, base + tag_bonus + scope_bonus + signal_bonus))

    notes = [
        "Simulation only: no network traffic, authentication, exploitation, or target interaction is performed.",
        f"Authorized scope checkpoint: {action.authorized_scope}",
    ]
    if score < 75:
        notes.append("Detection opportunity should be clarified before execution in a real assessment.")

    return TimelineEvent(
        sequence=sequence,
        action=action,
        detection_hints=hints,
        coverage_score=score,
        notes=tuple(notes),
    )


def _coverage_gap(event: TimelineEvent) -> str:
    return f"{event.action.id}: improve detection notes for '{event.action.title}' before operational use."
