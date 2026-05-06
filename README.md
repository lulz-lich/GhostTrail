# GhostTrail

GhostTrail is a safe red-team operation trace simulator for authorized assessment planning, detection-readiness reviews, and stakeholder reporting.

It is designed for a professional cybersecurity portfolio: modular Python architecture, polished terminal UX, contextual ASCII visuals, local-only simulation, example data, tests, and clear ethical boundaries.

## What It Does

GhostTrail loads an explicitly authorized JSON operation plan and produces a simulated trace of defensive visibility opportunities. It helps answer practical questions before an assessment begins:

- What actions are in scope?
- What telemetry should defenders expect?
- Where are detection notes weak or missing?
- What evidence can be packaged for stakeholders?

GhostTrail does not scan networks, exploit systems, collect credentials, bypass controls, establish persistence, hide activity, or interact with real targets.

## Why This Project Exists

A strong offensive-security portfolio should demonstrate more than tools that "do things." It should show judgment, authorization discipline, OPSEC awareness, reporting maturity, and the ability to build maintainable security automation.

GhostTrail focuses on the professional side of red-team and ethical-hacking workflows: planning, traceability, detection awareness, and clean communication.

## Features

- Local-only simulation of authorized assessment plans
- Explicit authorization and scope validation
- Strict scope mapping validation (every action must map to a declared authorized scope item)
- Detection-readiness scoring for each action
- Readiness KPIs: overall score, detection-ready action rate, and high-risk action count
- Contextual ASCII art tied to startup, scan, warning, report, and completion states
- Rich terminal panels, tables, progress bars, and status indicators
- Markdown report generation for stakeholder review
- Optional JSON report output for automation pipelines
- Example synthetic engagement plan
- Pytest coverage for plan validation, simulation, and reporting

## Safety Model

GhostTrail is intentionally constrained:

- No live scanning
- No exploitation
- No credential collection
- No malware or payload generation
- No stealth, persistence, or evasion logic
- No destructive behavior
- No real-world target interaction

All workflows use local JSON plans and synthetic examples.

## Installation

```bash
python -m venv .venv
. .venv/Scripts/activate
python -m pip install -e .[dev]
```

On macOS or Linux, activate the environment with:

```bash
source .venv/bin/activate
```

## Quick Start

Inspect the included authorized tabletop plan:

```bash
ghosttrail inspect examples/authorized_tabletop.json
# alias
ghosttrail analyze examples/authorized_tabletop.json
```

Run a simulation with detailed detection hints:

```bash
ghosttrail simulate-plan examples/authorized_tabletop.json --details
# alias
ghosttrail simulate examples/authorized_tabletop.json --details
```

Board-only tactical timeline view:

```bash
ghosttrail board examples/authorized_tabletop.json
```

Generate a Markdown report:

```bash
ghosttrail report examples/authorized_tabletop.json --output reports/contoso-tabletop.md
```

Generate Markdown and JSON reports:

```bash
ghosttrail report examples/authorized_tabletop.json --output reports/contoso-tabletop.md --json-output reports/contoso-tabletop.json
```

## Plan Format

Plans are JSON files with explicit authorization, declared scope, and synthetic actions.

```json
{
  "name": "Authorized Detection Readiness Tabletop",
  "owner": "Security Engineering",
  "engagement_id": "GT-2026-001",
  "authorization": "Authorized internal tabletop simulation for defensive validation only.",
  "scope": ["Synthetic asset inventory"],
  "actions": [
    {
      "id": "ACT-001",
      "title": "Map declared assets",
      "type": "recon",
      "description": "Review approved inventory and expected visibility signals.",
      "authorized_scope": "Synthetic asset inventory",
      "expected_signal": "Inventory delta is reviewed by defenders.",
      "risk": "low",
      "tags": ["asm", "passive"]
    }
  ]
}
```

Supported action types:

- `recon`
- `web_review`
- `identity_review`
- `cloud_review`
- `secret_review`
- `reporting`

Supported risk levels:

- `info`
- `low`
- `medium`
- `high`

## Architecture

```text
ghosttrail/
  cli.py                 Typer command surface
  models.py              Typed dataclasses and enums
  plans.py               JSON loading and validation
  simulator.py           Detection-readiness simulation engine
  reporting/writers.py   Markdown and JSON report writers
  ui/ascii.py            Contextual ASCII motifs
  ui/console.py          Rich terminal rendering
examples/
  authorized_tabletop.json
tests/
  test_plans.py
  test_simulator.py
  test_reporting.py
```

## Testing

```bash
pytest
```

## Quality

```bash
ruff check ghosttrail tests
pytest -q
```

## CI

GitHub Actions runs lint + tests on pushes and pull requests:

- `.github/workflows/ci.yml`

## Portfolio Notes

GhostTrail demonstrates:

- Safe offensive-security tooling design
- Modular Python package architecture
- CLI product thinking with clean terminal UX
- Detection engineering awareness
- Report generation and stakeholder communication
- Ethical boundaries and explicit authorization handling

## Professional Repository Assets

- CI workflow: `.github/workflows/ci.yml`
- PR template: `.github/pull_request_template.md`
- Contribution guide: `CONTRIBUTING.md`
- Security policy: `SECURITY.md`
- Changelog: `CHANGELOG.md`
- Operator runbook: `docs/guides/operator-runbook.md`
- Portfolio demo guide: `docs/guides/portfolio-showcase.md`

## Roadmap

Near-term improvements that stay within the safety model:

- Add more synthetic plan templates
- Add local sample log correlation without live collection
- Export report summaries as CSV
- Add optional Textual TUI for interactive tabletop walkthroughs
- Add policy checks for missing scope, weak authorization, and unclear detection ownership

## Additional Example

Cloud and identity tabletop scenario:

```bash
ghosttrail simulate examples/authorized_cloud_identity_tabletop.json --details
```

## Ethical Use

Only use GhostTrail for authorized, defensive, educational, or internal tabletop workflows. If a feature would enable unauthorized access, stealth, persistence, credential theft, malware behavior, or destructive activity, it does not belong in this project.

## Contributing

See `CONTRIBUTING.md` for workflow, quality checks, and safety guardrails.
