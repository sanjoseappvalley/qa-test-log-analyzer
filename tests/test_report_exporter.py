import pytest
import json
from pathlib import Path
from log_parser import LogParser
from report_exporter import ReportExporter


@pytest.fixture
def parser():
    path = Path(__file__).parent.parent / "test_run.log"
    return LogParser(path)


def test_export_json(tmp_path, parser):
    json_file = tmp_path / "report.json"

    exporter = ReportExporter(parser)
    exporter.to_json(json_file)

    report = json.loads(json_file.read_text())
    assert report["summary"] == {"passed": 2, "failed": 2, "total": 4}
    assert report["failed_tests"] == [
        {"test": "test_checkout_payment", "error": "AssertionError: Expected 200, got 500"},
        {"test": "test_profile_upload", "error": "TimeoutError: Element not visible"},
    ]
    assert report["slowest_passing_test"] == {"test": "test_checkout_payment", "duration_ms": 450}


def test_export_markdown(tmp_path, parser):
    markdown_file = tmp_path / "report.md"

    exporter = ReportExporter(parser)
    exporter.to_markdown(markdown_file)

    markdown = markdown_file.read_text()
    assert "# Test Execution Report" in markdown
    assert "Passed:** 2" in markdown
    assert "Failed:** 2" in markdown
    assert "Total:** 4" in markdown
    assert "test_checkout_payment" in markdown
    assert "AssertionError: Expected 200, got 500" in markdown
    assert "test_profile_upload" in markdown
    assert "TimeoutError: Element not visible" in markdown
    assert "450ms" in markdown