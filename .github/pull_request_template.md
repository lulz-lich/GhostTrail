## Summary

Describe what changed and why.

## Security and safety review

- [ ] Change remains local-only and simulation-focused.
- [ ] No exploitation, persistence, credential access, stealth, or destructive behavior.
- [ ] Authorization and scope constraints are preserved or improved.

## Validation

- [ ] `ruff check ghosttrail tests`
- [ ] `pytest -q`
- [ ] Manual CLI smoke test (if command behavior changed)

## Documentation

- [ ] README/docs updated when command output or workflow changed.