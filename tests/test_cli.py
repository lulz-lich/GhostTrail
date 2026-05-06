from pathlib import Path

from typer.testing import CliRunner

from ghosttrail.cli import app

runner = CliRunner()
PLAN = Path("examples/authorized_tabletop.json")


def test_help_works() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "simulate" in result.stdout


def test_analyze_alias_runs() -> None:
    result = runner.invoke(app, ["analyze", str(PLAN)])
    assert result.exit_code == 0
    assert "operation brief" in result.stdout


def test_simulate_alias_runs() -> None:
    result = runner.invoke(app, ["simulate", str(PLAN)])
    assert result.exit_code == 0
    assert "assessment summary" in result.stdout