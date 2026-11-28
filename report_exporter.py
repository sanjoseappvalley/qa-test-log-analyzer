import json
from pathlib import Path
from log_parser import LogParser


class ReportExporter:
    """Export parsed LogParser data to JSON or Markdown."""

    def __init__(self, parser: LogParser) -> None:
        self.parser = parser

    def _build_report_data(self) -> dict:
        """Gather structured data directly from the parser's public methods."""
        slowest = self.parser.get_slowest_passing_test()
        return {
            "summary": self.parser.get_summary(),
            "failed_tests": self.parser.get_failed_tests(),
            "slowest_passing_test": (
                {"test": slowest[0], "duration_ms": slowest[1]} if slowest else None
            ),
        }

    def to_json(self, output_path: str | Path) -> None:
        data = self._build_report_data()
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def to_markdown(self, output_path: str | Path) -> str:
        data = self._build_report_data()
        summary = data["summary"]
        failed = data["failed_tests"]
        slowest = data["slowest_passing_test"]

        lines = [
            "# Test Execution Report",
            "",
            "## Summary",
            f"- **Total:** {summary['total']}",
            f"- **Passed:** {summary['passed']}",
            f"- **Failed:** {summary['failed']}",
            "",
        ]

        if slowest:
            lines.append(
                f"**Slowest Passing Test:** `{slowest['test']}` ({slowest['duration_ms']}ms)\n"
            )

        if failed:
            lines.extend(["## Failed Tests", "", "| Test | Error |", "| --- | --- |"])
            for item in failed:
                lines.append(f"| `{item['test']}` | {item['error'] or 'N/A'} |")

        markdown = "\n".join(lines) + "\n"
        Path(output_path).write_text(markdown, encoding="utf-8")
        return markdown

if __name__ == "__main__":
    base_dir = Path(__file__).parent
    parser = LogParser(base_dir / "test_run.log")
    exporter = ReportExporter(parser)

    json_path = base_dir / "report.json"
    markdown_path = base_dir / "report.md"

    exporter.to_json(json_path)
    md_content = exporter.to_markdown(markdown_path)

    print("=== Generated Markdown ===")
    print(md_content)
    print("=== Generated JSON ===")
    print(json_path.read_text(encoding="utf-8"))
