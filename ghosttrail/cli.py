from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer

from ghosttrail.models import OperationPlan
from ghosttrail.plans import PlanValidationError, load_plan
from ghosttrail.reporting.writers import write_json_report, write_markdown_report
from ghosttrail.simulator import simulate
from ghosttrail.ui.ascii import Banner
from ghosttrail.ui.console import console, print_banner, print_event_details, print_plan_summary, print_result_summary, print_timeline, run_scan_animation

app = typer.Typer(
    help="Safe red-team operation trace simulator for authorized assessment planning and detection readiness.",
    no_args_is_help=True,
)


def _load_or_exit(plan: Path) -> OperationPlan:
    try:
        return load_plan(plan)
    except PlanValidationError as exc:
        print_banner(Banner.WARNING, "validation blocked")
        console.print(f"[red]Plan validation failed:[/red] {exc}")
        raise typer.Exit(code=1) from exc


@app.command("inspect")
def inspect(plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan.")) -> None:
    """Validate and summarize an authorized synthetic operation plan."""

    loaded = _load_or_exit(plan)

    print_banner(Banner.STARTUP, "ghosttrail")
    print_plan_summary(loaded)


@app.command("analyze")
def analyze(plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan.")) -> None:
    """Alias for inspect to support common operator terminology."""
    inspect(plan)


@app.command("simulate-plan")
def simulate_plan(
    plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan."),
    details: bool = typer.Option(False, "--details", "-d", help="Show per-action detection hints and operator notes."),
) -> None:
    """Run a local-only detection-readiness simulation."""

    loaded = _load_or_exit(plan)

    print_banner(Banner.SCAN, "begin simulation")
    print_plan_summary(loaded)
    run_scan_animation(len(loaded.actions))
    result = simulate(loaded)
    print_timeline(result)
    if details:
        for event in result.events:
            print_event_details(event)
    print_result_summary(result)


@app.command("simulate")
def simulate_alias(
    plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan."),
    details: bool = typer.Option(False, "--details", "-d", help="Show per-action detection hints and operator notes."),
) -> None:
    """Alias for simulate-plan."""
    simulate_plan(plan, details)


@app.command("board")
def board(plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan.")) -> None:
    """Show only the tactical timeline board without detailed notes."""
    loaded = _load_or_exit(plan)
    result = simulate(loaded)
    print_banner(Banner.SCAN, "tactical board")
    print_plan_summary(loaded)
    print_timeline(result)


@app.command("report")
def report(
    plan: Path = typer.Argument(..., help="Path to a GhostTrail JSON operation plan."),
    output: Path = typer.Option(Path("reports/ghosttrail-report.md"), "--output", "-o", help="Report output path."),
    json_output: Optional[Path] = typer.Option(None, "--json-output", help="Optional JSON report output path."),
) -> None:
    """Generate stakeholder-ready Markdown and optional JSON reports."""

    loaded = _load_or_exit(plan)

    print_banner(Banner.REPORT, "generate report")
    result = simulate(loaded)
    markdown_path = write_markdown_report(result, output)
    console.print(f"[green]Markdown report written:[/green] {markdown_path}")
    if json_output:
        json_path = write_json_report(result, json_output)
        console.print(f"[green]JSON report written:[/green] {json_path}")
    print_banner(Banner.COMPLETE, "complete")


if __name__ == "__main__":
    app()
