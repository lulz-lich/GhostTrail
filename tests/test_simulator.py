from pathlib import Path

from ghosttrail.plans import load_plan
from ghosttrail.simulator import simulate


def test_simulation_creates_event_for_each_action() -> None:
    plan = load_plan(Path("examples/authorized_tabletop.json"))
    result = simulate(plan)

    assert len(result.events) == len(plan.actions)
    assert 0 <= result.overall_score <= 100
    assert 0 <= result.detection_rate <= 100
    assert result.high_risk_actions >= 0
    assert result.events[0].detection_hints


def test_simulation_is_local_only_in_notes() -> None:
    plan = load_plan(Path("examples/authorized_tabletop.json"))
    result = simulate(plan)

    assert "no network traffic" in result.events[0].notes[0]
