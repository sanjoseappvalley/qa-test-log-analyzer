# QA Test Log Analyzer & Reporting Pipeline

A modular, zero-dependency Python CLI tool that parses raw test execution logs into structured JSON, Markdown summaries, and a standalone HTML QA dashboard.

> **AI-Assisted Test Engineering Showcase:** This project was built using an AI-assisted engineering workflow—combining modular Object-Oriented design, prompt-driven code generation, critical code review, and comprehensive `pytest` verification to accelerate test tooling development without sacrificing reliability.

---

## Features

* **Log Parsing (`LogParser`):** Extracts pass/fail metrics, failure stack details, and slowest execution times from raw test logs with defensive string and regex handling.
* **Multi-Format Reporting (`ReportExporter`):** Converts parsed test metrics into machine-readable `report.json` and PR-ready `report.md` summaries.
* **Standalone HTML Dashboard (`DashboardGenerator`):** Generates a self-contained, zero-dependency `dashboard.html` featuring KPI cards, pass-rate progress visualization, XSS-safe HTML escaping, and a failure breakdown table.
* **CLI Entry Point (`cli.py`):** Accepts dynamic log paths and custom output directories via `argparse` for seamless CI/CD integration.
* **Automated Test Suite (`pytest`):** Full unit and CLI test coverage using `tmp_path`, fixtures, `capsys`, and exception assertions.

---

## Project Structure

```text
├── cli.py                      # Command-line interface entry point (argparse)
├── log_parser.py               # LogParser class for raw log extraction
├── report_exporter.py          # ReportExporter class for JSON & Markdown output
├── dashboard_generator.py      # DashboardGenerator class for standalone HTML UI
├── test_run.log                # Sample test execution log
├── reports/                    # Sample generated outputs
│   ├── report.json
│   ├── report.md
│   └── dashboard.html
└── tests/
    ├── test_log_parser.py      # Unit tests for log parsing & edge cases
    ├── test_report_exporter.py # Unit tests for JSON/Markdown export
    └── test_cli.py             # End-to-end CLI & stdout/error tests
```

---

## Sample Generated Outputs

* [Sample Markdown Summary](reports/report.md)
* [Sample JSON Output](reports/report.json)
* [Sample HTML Dashboard Source](reports/dashboard.html)

---

## Quick Start

### 1. Prerequisites
* Python 3.10+
* `pytest` (for running the test suite)

```bash
pip install pytest
```

### 2. Generate Reports & Dashboard
Run the CLI against the included sample log (or any compatible `.log` file):

```bash
# Outputs report.json, report.md, and dashboard.html into ./reports/
python cli.py test_run.log

# Specify a custom output directory
python cli.py path/to/your_run.log --output-dir custom_reports/
```

Open `reports/dashboard.html` in any web browser to view the interactive summary.

### 3. Run the Test Suite
```bash
python -m pytest -v
```

---

## Sample Log Format

`LogParser` expects timestamped or prefixed test lines formatted as follows:

```text
[2026-11-26 10:00:01] INFO: Starting test suite
[2026-11-26 10:00:02] PASS: test_login_valid_user (120ms)
[2026-11-26 10:00:05] FAIL: test_checkout_payment - AssertionError: Expected 200, got 500
```

---

## Engineering Highlights & Lessons Learned

* **Single Responsibility & Composition:** Separated data extraction (`LogParser`), serialization (`ReportExporter`), presentation (`DashboardGenerator`), and user input (`cli.py`) into loosely coupled modules.
* **Human-in-the-Loop Verification:** Audited and refactored AI-generated boilerplate to enforce UTF-8 file handling, prevent `pytest` class-collection collisions, escape dynamic HTML strings, and cover empty/malformed log edge cases.
