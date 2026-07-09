import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found at /app/report.json"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_is_valid_json():
    """The report file contains valid JSON."""
    content = Path("/app/report.json").read_text()
    data = json.loads(content)
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """The report correctly counts the total number of log lines."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in data, "missing key 'total_requests'"
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data['total_requests']}"
    )


def test_unique_ips():
    """The report correctly counts unique client IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "unique_ips" in data, "missing key 'unique_ips'"
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data['unique_ips']}"
    )


def test_top_path():
    """The report correctly identifies the most-requested URL path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "top_path" in data, "missing key 'top_path'"
    assert data["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {data['top_path']!r}"
    )
