from pathlib import Path

from ghosttrail.plans import load_plan
from ghosttrail.reporting.writers import write_json_report, write_markdown_report
from ghosttrail.simulator import simulate


def test_markdown_report_contains_ethics_statement(tmp_path: Path) -> None:
    result = simulate(load_plan(Path("examples/authorized_tabletop.json")))
    report_path = write_markdown_report(result, tmp_path / "report.md")

    content = report_path.read_text(encoding="utf-8")
    assert "Ethical Use Statement" in content
    assert "does not perform scanning" in content


def test_json_report_is_written(tmp_path: Path) -> None:
    result = simulate(load_plan(Path("examples/authorized_tabletop.json")))
    report_path = write_json_report(result, tmp_path / "report.json")

    assert report_path.exists()
    assert "overall_score" in report_path.read_text(encoding="utf-8")
