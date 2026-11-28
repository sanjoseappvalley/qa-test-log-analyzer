from pathlib import Path
import pytest

from log_parser import LogParser


def test_empty_log_file(tmp_path):
    log_file = tmp_path / "empty.log"
    log_file.write_text("")

    parser = LogParser(log_file)

    assert parser.get_summary() == {"passed": 0, "failed": 0, "total": 0}
    assert parser.get_failed_tests() == []
    assert parser.get_slowest_passing_test() is None


def test_log_with_no_failures(tmp_path):
    log_file = tmp_path / "passing.log"
    log_file.write_text("PASS: test_login - 12 ms\nPASS: test_logout - 8 ms\n")

    parser = LogParser(log_file)

    assert parser.get_summary() == {"passed": 2, "failed": 0, "total": 2}
    assert parser.get_failed_tests() == []
    assert parser.get_slowest_passing_test() == ("test_login", 12)


def test_failure_without_error_message(tmp_path):
    log_file = tmp_path / "failure.log"
    log_file.write_text("FAIL: test_checkout\n")

    parser = LogParser(log_file)

    assert parser.get_summary() == {"passed": 0, "failed": 1, "total": 1}
    assert parser.get_failed_tests() == [{"test": "test_checkout", "error": ""}]


def test_log_with_real_logs():
    path = Path(__file__).parent.parent / "test_run.log"
    parser = LogParser(path)

    assert parser.get_summary() == {"passed": 2, "failed": 2, "total": 4}
    assert parser.get_failed_tests() == [
        {"test": "test_checkout_payment", "error": "AssertionError: Expected 200, got 500"},
        {"test": "test_profile_upload", "error": "TimeoutError: Element not visible"},
    ]
    assert parser.get_slowest_passing_test() == ("test_checkout_payment", 450)
