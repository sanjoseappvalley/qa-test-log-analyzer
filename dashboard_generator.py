import html
import json
from pathlib import Path


class DashboardGenerator:
    """Generate a standalone HTML QA dashboard from a report.json file."""

    def __init__(self, json_path: str | Path) -> None:
        self.json_path = Path(json_path)
        self.data = json.loads(self.json_path.read_text(encoding="utf-8"))

    def render_html(self, output_path: str | Path) -> Path:
        summary = self.data.get("summary", {"passed": 0, "failed": 0, "total": 0})
        failed_tests = self.data.get("failed_tests", [])
        slowest = self.data.get("slowest_passing_test")

        total = summary["total"]
        passed = summary["passed"]
        failed = summary["failed"]
        pass_rate = round((passed / total) * 100, 1) if total > 0 else 0.0

        slowest_label = (
            f"{html.escape(slowest['test'])} ({slowest['duration_ms']}ms)"
            if slowest
            else "N/A"
        )

        failure_rows = "\n".join(
            f"""
            <tr>
                <td><code>{html.escape(item['test'])}</code></td>
                <td class="error-cell">{html.escape(item['error'] or 'No error details')}</td>
            </tr>
            """
            for item in failed_tests
        ) or '<tr><td colspan="2" class="empty-state">All tests passed!</td></tr>'

        dashboard_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>QA Test Execution Dashboard</title>
    <style>
        body {{ font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #e2e8f0; margin: 0; padding: 2rem; }}
        .container {{ max-width: 960px; margin: 0 auto; }}
        h1 {{ margin-bottom: 0.25rem; }}
        .subtitle {{ color: #94a3b8; margin-bottom: 2rem; }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }}
        .card {{ background: #1e293b; border-radius: 10px; padding: 1.25rem; border: 1px solid #334155; }}
        .card-label {{ font-size: 0.85rem; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.05em; }}
        .card-value {{ font-size: 2rem; font-weight: 700; margin-top: 0.5rem; }}
        .pass {{ color: #4ade80; }}
        .fail {{ color: #f87171; }}
        .bar-container {{ background: #334155; border-radius: 999px; height: 14px; overflow: hidden; margin-bottom: 2rem; }}
        .bar-fill {{ background: #4ade80; height: 100%; width: {pass_rate}%; transition: width 0.3s ease; }}
        table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 10px; overflow: hidden; }}
        th, td {{ text-align: left; padding: 0.9rem 1rem; border-bottom: 1px solid #334155; }}
        th {{ background: #020617; color: #94a3b8; font-size: 0.85rem; text-transform: uppercase; }}
        .error-cell {{ color: #fca5a5; font-family: monospace; font-size: 0.9rem; }}
        .empty-state {{ text-align: center; color: #4ade80; padding: 2rem; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>QA Test Execution Dashboard</h1>
        <p class="subtitle">Source: {html.escape(self.json_path.name)} &bull; Pass Rate: <strong>{pass_rate}%</strong></p>

        <div class="grid">
            <div class="card"><div class="card-label">Total Tests</div><div class="card-value">{total}</div></div>
            <div class="card"><div class="card-label">Passed</div><div class="card-value pass">{passed}</div></div>
            <div class="card"><div class="card-label">Failed</div><div class="card-value fail">{failed}</div></div>
            <div class="card"><div class="card-label">Slowest Passing</div><div class="card-value" style="font-size: 1.1rem;">{slowest_label}</div></div>
        </div>

        <div class="bar-container" title="Pass Rate: {pass_rate}%">
            <div class="bar-fill"></div>
        </div>

        <h2>Failure Breakdown</h2>
        <table>
            <thead>
                <tr><th>Failed Test</th><th>Error Details</th></tr>
            </thead>
            <tbody>
                {failure_rows}
            </tbody>
        </table>
    </div>
</body>
</html>
"""
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(dashboard_html, encoding="utf-8")
        return out
