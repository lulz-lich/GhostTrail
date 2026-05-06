from __future__ import annotations

import time

from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.table import Table
from rich.text import Text

from ghosttrail.models import OperationPlan, SimulationResult, TimelineEvent
from ghosttrail.ui.ascii import Banner, get_banner

console = Console()

THEME = {
    "border": "green3",
    "accent": "bright_green",
    "muted": "grey62",
    "warn": "yellow3",
    "danger": "red3",
}


def print_banner(kind: Banner, title: str | None = None) -> None:
    border = THEME["warn"] if kind == Banner.WARNING else THEME["border"]
    console.print(Panel(get_banner(kind), title=title, border_style=border, padding=(1, 2)))


def print_plan_summary(plan: OperationPlan) -> None:
    scope = "\n".join(f"[green]>[/green] {item}" for item in plan.scope)
    body = (
        f"[bold bright_green]{plan.name}[/bold bright_green]\n"
        f"Engagement: [white]{plan.engagement_id}[/white]\n"
        f"Owner: [white]{plan.owner}[/white]\n\n"
        f"[grey62]Authorization[/grey62]\n{plan.authorization}\n\n"
        f"[grey62]Declared scope[/grey62]\n{scope}"
    )
    console.print(Panel(body, title="operation brief", border_style=THEME["border"]))


def run_scan_animation(total: int) -> None:
    with Progress(
        SpinnerColumn(style=THEME["accent"]),
        TextColumn("[bright_green]mapping declared trace[/bright_green]"),
        BarColumn(bar_width=34, complete_style="green3", finished_style="bright_green"),
        TextColumn("{task.completed}/{task.total}"),
        TimeElapsedColumn(),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("simulate", total=total)
        for _ in range(total):
            progress.advance(task)
            time.sleep(0.04)


def print_timeline(result: SimulationResult) -> None:
    table = Table(title="simulated operation timeline", border_style=THEME["border"], header_style="bright_green")
    table.add_column("#", justify="right", style="grey62", no_wrap=True)
    table.add_column("Action")
    table.add_column("Type", style="cyan")
    table.add_column("Risk")
    table.add_column("Coverage", justify="right")
    table.add_column("Primary Signal")

    for event in result.events:
        table.add_row(
            str(event.sequence),
            event.action.title,
            event.action.action_type.value,
            _risk_text(event.action.risk.value),
            _coverage_text(event.coverage_score),
            event.action.expected_signal,
        )
    console.print(table)


def print_event_details(event: TimelineEvent) -> None:
    hints = "\n".join(
        f"[green]>[/green] {hint.name}: [grey82]{hint.signal}[/grey82] ([cyan]{hint.log_source}[/cyan])"
        for hint in event.detection_hints
    )
    notes = "\n".join(f"[grey62]-[/grey62] {note}" for note in event.notes)
    console.print(
        Panel(
            f"[bold]{event.action.title}[/bold]\n\n{hints}\n\n[grey62]Notes[/grey62]\n{notes}",
            title=f"trace node {event.sequence:02d}",
            border_style=THEME["border"],
        )
    )


def print_result_summary(result: SimulationResult) -> None:
    status = "ready" if result.overall_score >= 75 else "needs review"
    color = "bright_green" if result.overall_score >= 75 else THEME["warn"]
    gap_text = "No major detection-readiness gaps identified." if not result.gaps else "\n".join(f"- {gap}" for gap in result.gaps)
    console.print(
        Panel(
            f"Readiness score: [{color}]{result.overall_score}/100[/{color}]\n"
            f"Detection-ready actions: [cyan]{result.detection_rate}%[/cyan]\n"
            f"High-risk actions: [yellow]{result.high_risk_actions}[/yellow]\n"
            f"Status: [{color}]{status}[/{color}]\n\n"
            f"[grey62]Gaps[/grey62]\n{gap_text}",
            title="assessment summary",
            border_style=color,
        )
    )


def _coverage_text(score: int) -> Text:
    color = "bright_green" if score >= 85 else "yellow3" if score >= 70 else "red3"
    return Text(f"{score}/100", style=color)


def _risk_text(risk: str) -> Text:
    color = {"info": "grey70", "low": "green3", "medium": "yellow3", "high": "red3"}.get(risk, "white")
    return Text(risk, style=color)
