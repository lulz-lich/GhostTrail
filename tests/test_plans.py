from pathlib import Path

import pytest

from ghosttrail.models import ActionType
from ghosttrail.plans import PlanValidationError, load_plan, plan_from_mapping


EXAMPLE = Path("examples/authorized_tabletop.json")


def test_load_example_plan() -> None:
    plan = load_plan(EXAMPLE)

    assert plan.name == "Contoso SaaS Detection Readiness Tabletop"
    assert plan.actions[0].action_type is ActionType.RECON
    assert len(plan.actions) == 4


def test_rejects_short_authorization() -> None:
    raw = {
        "name": "Weak Plan",
        "owner": "Lab",
        "engagement_id": "GT-TEST",
        "authorization": "approved",
        "scope": ["Synthetic scope"],
        "actions": [
            {
                "id": "A1",
                "title": "Review",
                "type": "reporting",
                "description": "Review only.",
                "authorized_scope": "Synthetic scope",
                "expected_signal": "Report produced locally.",
            }
        ],
    }

    with pytest.raises(PlanValidationError, match="Authorization statement"):
        plan_from_mapping(raw)


def test_rejects_authorization_without_authorized_keyword() -> None:
    raw = {
        "name": "Weak Auth Keyword",
        "owner": "Lab",
        "engagement_id": "GT-TEST",
        "authorization": "Internal tabletop simulation for defensive validation only.",
        "scope": ["Synthetic scope"],
        "actions": [
            {
                "id": "A1",
                "title": "Review",
                "type": "reporting",
                "description": "Review only.",
                "authorized_scope": "Synthetic scope",
                "expected_signal": "Report produced locally.",
            }
        ],
    }

    with pytest.raises(PlanValidationError, match="explicitly include authorized"):
        plan_from_mapping(raw)


def test_rejects_duplicate_action_ids() -> None:
    raw = {
        "name": "Duplicate Plan",
        "owner": "Lab",
        "engagement_id": "GT-TEST",
        "authorization": "Authorized local simulation with no target interaction.",
        "scope": ["Synthetic scope"],
        "actions": [
            {
                "id": "A1",
                "title": "Review one",
                "type": "reporting",
                "description": "Review only.",
                "authorized_scope": "Synthetic scope",
                "expected_signal": "Report produced locally.",
            },
            {
                "id": "A1",
                "title": "Review two",
                "type": "reporting",
                "description": "Review only.",
                "authorized_scope": "Synthetic scope",
                "expected_signal": "Report produced locally.",
            },
        ],
    }

    with pytest.raises(PlanValidationError, match="unique"):
        plan_from_mapping(raw)


def test_rejects_out_of_scope_action() -> None:
    raw = {
        "name": "Scope Mismatch",
        "owner": "Lab",
        "engagement_id": "GT-TEST",
        "authorization": "Authorized internal simulation for local defensive planning only.",
        "scope": ["Synthetic scope"],
        "actions": [
            {
                "id": "A1",
                "title": "Review one",
                "type": "reporting",
                "description": "Review only.",
                "authorized_scope": "Not declared",
                "expected_signal": "Report produced locally.",
            }
        ],
    }

    with pytest.raises(PlanValidationError, match="Out-of-scope"):
        plan_from_mapping(raw)
