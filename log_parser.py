import re
from pathlib import Path

class LogParser:

    def __init__(self, file_path):
        self.file_path = file_path
        with open(file_path, "r", encoding="utf-8") as file:
            self.lines = file.readlines()

    def get_summary(self):
        passed = 0
        failed = 0

        for line in self.lines:
            upper_line = line.upper()
            if "INFO" in upper_line:
                continue
            if "PASS:" in upper_line:
                passed += 1
            elif "FAIL:" in upper_line:
                failed += 1

        return {
            "passed": passed,
            "failed": failed,
            "total": passed + failed,
        }

    def get_failed_tests(self):
        failed_tests = []

        for line in self.lines:
            marker = line.upper().find("FAIL:")
            if marker == -1:
                continue

            failure_details = line[marker + len("FAIL:"):].strip()
            test_name, separator, error_message = failure_details.partition(" - ")
            failed_tests.append({
                "test": test_name.strip(),
                "error": error_message.strip() if separator else "",
            })

        return failed_tests

    def get_slowest_passing_test(self):
        slowest_test = None

        for line in self.lines:
            upper_line = line.upper()
            if "INFO" in upper_line:
                continue

            marker = upper_line.find("PASS:")
            if marker == -1:
                continue

            details = line[marker + len("PASS:"):].strip()
            duration_match = re.search(
                r"(\d+(?:\.\d+)?)\s*ms\b", details, re.IGNORECASE
            )
            if duration_match is None:
                continue

            test_name = details[:duration_match.start()].strip()
            test_name = test_name.rstrip(" -:(").strip()
            if not test_name:
                continue

            duration_ms = float(duration_match.group(1))
            if duration_ms.is_integer():
                duration_ms = int(duration_ms)

            if slowest_test is None or duration_ms > slowest_test[1]:
                slowest_test = (test_name, duration_ms)

        return slowest_test
