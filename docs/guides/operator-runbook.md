# Operator Runbook

This runbook is for authorized internal tabletop simulations only.

## Preconditions

- Explicit written authorization exists.
- Scope is declared and approved.
- Inputs are synthetic/local.
- Stakeholders understand this is simulation-only analysis.

## Standard execution flow

1. Validate plan:

```bash
ghosttrail inspect examples/authorized_tabletop.json
```

2. Run simulation with details:

```bash
ghosttrail simulate examples/authorized_tabletop.json --details
```

3. Generate reports:

```bash
ghosttrail report examples/authorized_tabletop.json --output reports/operation.md --json-output reports/operation.json
```

## Interpretation guidance

- `overall_score`: overall defensive readiness confidence.
- `detection_rate`: percent of actions at acceptable readiness.
- `high_risk_actions`: number of actions requiring stronger controls and review.
- `gaps`: prioritized items to address before any live authorized assessment.

## Abort conditions

Stop and escalate if:
- Authorization statement is missing/unclear.
- Scope mapping fails.
- A requested change introduces live or unsafe behavior.