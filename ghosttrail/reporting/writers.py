from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from ghosttrail.models import SimulationResult


def write_json_report(result: SimulationResult, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(asdict(result), indent=2, default=str), encoding="utf-8")
    return path


def write_markdown_report(result: SimulationResult, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    plan = result.plan
    lines = [
        f"# GhostTrail Report: {plan.name}",
        "",
        "## Executive Summary",
        "",
        f"- Engagement ID: `{plan.engagement_id}`",
        f"- Owner: {plan.owner}",
        f"- Detection-readiness score: **{result.overall_score}/100**",
        f"- Detection-ready action rate: **{result.detection_rate}%**",
        f"- High-risk actions in plan: **{result.high_risk_actions}**",
        "- Safety model: simulation only; no live target interaction, exploitation, persistence, or credential collection.",
        "",
        "## Authorization",
        "",
        plan.authorization,
        "",
        "## Authorized Scope",
        "",
    ]

    lines.extend(f"- {item}" for item in plan.scope)
    lines.extend(["", "## Simulated Timeline", ""])

    for event in result.events:
        lines.extend(
            [
                f"### {event.sequence}. {event.action.title}",
                "",
                f"- Action ID: `{event.action.id}`",
                f"- Type: `{event.action.action_type.value}`",
                f"- Risk: `{event.action.risk.value}`",
                f"- Coverage score: **{event.coverage_score}/100**",
                f"- Authorized scope checkpoint: {event.action.authorized_scope}",
                f"- Expected signal: {event.action.expected_signal}",
                "",
                "Detection opportunities:",
                "",
            ]
        )
        lines.extend(
            f"- **{hint.name}**: {hint.signal} (`{hint.log_source}`, confidence: `{hint.confidence}`)"
            for hint in event.detection_hints
        )
        lines.extend(["", "Operator notes:", ""])
        lines.extend(f"- {note}" for note in event.notes)
        lines.append("")

    lines.extend(["## Readiness Gaps", ""])
    if result.gaps:
        lines.extend(f"- {gap}" for gap in result.gaps)
    else:
        lines.append("No major detection-readiness gaps identified in this simulation.")

    lines.extend(
        [
            "",
            "## Ethical Use Statement",
            "",
            "GhostTrail is designed for authorized planning, tabletop simulation, detection engineering, and reporting workflows. It does not perform scanning, exploitation, persistence, stealth operations, credential access, or destructive activity.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
