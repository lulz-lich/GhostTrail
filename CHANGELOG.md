# Changelog

All notable changes to this project are documented in this file.

## [1.0.0] - 2026-05-06

### Added
- Professional CLI for authorized red-team tabletop simulation (`inspect`, `analyze`, `simulate-plan`, `simulate`, `board`, `report`).
- Contextual ASCII and tactical terminal rendering with Rich panels, progress, tables, and status output.
- Detection-readiness simulation engine with per-action hints and coverage scoring.
- Markdown and JSON report generation for stakeholder communication and automation.
- Strong safety model documentation and explicit ethical-use boundaries.
- CI pipeline with lint and test gates.
- Contribution workflow and issue templates for safety and feature requests.

### Changed
- Hardened plan validation requiring explicit authorized language and strict scope-to-action mapping.
- Added additional readiness KPIs: detection-ready action rate and high-risk action count.
- Resolved packaging/import ambiguity by standardizing on the `ghosttrail/` package path.

### Tested
- Ruff lint checks passing.
- Pytest suite passing.
- CLI command help and simulation flows validated.
