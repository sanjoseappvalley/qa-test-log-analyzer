import json
from pathlib import Path
import pytest
from cli import main


def test_cli_generates_reports_in_output_dir(tmp_path):
    # sample_log = Path(__file__).with_name("test_run.log")
    sample_log = Path(__file__).parent.parent / "test_run.log"
    output_dir = tmp_path / "custom_reports"

    # Simulate running: python cli.py test_run.log -o <tmp_path>/custom_reports
    main([str(sample_log), "-o", str(output_dir)])

    json_file = output_dir / "report.json"
    md_file = output_dir / "report.md"

    assert json_file.exists()
    assert md_file.exists()

    data = json.loads(json_file.read_text(encoding="utf-8"))
    assert data["summary"] == {"passed": 2, "failed": 2, "total": 4}
    assert "# Test Execution Report" in md_file.read_text(encoding="utf-8")


def test_cli_missing_log_file_raises_error(tmp_path):
    missing_file = tmp_path / "does_not_exist.log"

    with pytest.raises(FileNotFoundError, match="Log file not found"):
        main([str(missing_file), "-o", str(tmp_path)])


def test_cli_captures_stdout_message(tmp_path, capsys):
    sample_log = Path(__file__).parent.parent / "test_run.log"

    main([str(sample_log), "-o", str(tmp_path)])

    # capsys captures everything printed to the terminal via print()
    captured = capsys.readouterr()
    assert "Reports generated in" in captured.out
    assert "report.json" in captured.out
    assert "report.md" in captured.out
