# Portfolio Showcase Guide

Use this sequence for a clean demo in interviews, GitHub videos, or LinkedIn posts.

## 1. Validate plan

```bash
ghosttrail inspect examples/authorized_tabletop.json
```

What to highlight:
- explicit authorization statement
- declared scope checkpoints
- safe simulation model

## 2. Run tactical simulation

```bash
ghosttrail simulate examples/authorized_tabletop.json --details
```

What to highlight:
- contextual ASCII and state transitions
- timeline with action type, risk, and coverage
- per-node detection opportunities and operator notes

## 3. Generate report artifacts

```bash
ghosttrail report examples/authorized_tabletop.json --output reports/tabletop.md --json-output reports/tabletop.json
```

What to highlight:
- stakeholder-ready markdown output
- machine-readable JSON summary for automation
- ethical use statement in final artifact

## Suggested resume bullet

Built GhostTrail, a modular Python CLI for authorized red-team tabletop simulation with OPSEC-aware detection-readiness scoring, contextual terminal UX, and automated reporting.