# Contributing to GhostTrail

Thanks for helping improve GhostTrail.

## Project principles

- Safety first: authorized, local-only, simulation workflows.
- Professional output: clear docs, maintainable code, predictable UX.
- No abuse features: no exploitation, persistence, stealth, credential theft, or destructive behavior.

## Development setup

```bash
python -m venv .venv
. .venv/Scripts/activate
python -m pip install -e .[dev]
```

## Quality checks

```bash
ruff check ghosttrail tests
pytest -q
```

## Pull request checklist

- Feature aligns with ethical scope and security policy.
- Tests cover new behavior or validation logic.
- README/docs updated when UX or commands change.
- Output remains clear, consistent, and operator-friendly.

## Scope guardrails

PRs adding unauthorized or harmful capability will be rejected. When in doubt, propose safe simulations, synthetic datasets, and passive analysis patterns.