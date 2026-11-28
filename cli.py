import argparse
from pathlib import Path
from log_parser import LogParser
from report_exporter import ReportExporter
from dashboard_generator import DashboardGenerator

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Parse test execution logs and export JSON/Markdown reports."
    )
    parser.add_argument(
        "log_file",
        type=Path,
        help="Path to the input .log file",
    )
    parser.add_argument(
        "-o", "--output-dir",
        type=Path,
        default=Path("reports"),
        help="Directory to save report.json and report.md (default: ./reports)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    if not args.log_file.exists():
        raise FileNotFoundError(f"Log file not found: {args.log_file}")

    log_parser = LogParser(args.log_file)
    exporter = ReportExporter(log_parser)

    json_path = args.output_dir / "report.json"
    md_path = args.output_dir / "report.md"

    exporter.to_json(json_path)
    exporter.to_markdown(md_path)

    dashboard_path = args.output_dir / "dashboard.html"
    DashboardGenerator(json_path).render_html(dashboard_path)
    print(f"  - {dashboard_path.name}")

    print(f"Reports generated in {args.output_dir.resolve()}:")
    print(f"  - {json_path.name}")
    print(f"  - {md_path.name}")


if __name__ == "__main__":
    main()
