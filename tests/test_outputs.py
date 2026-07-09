import json
from pathlib import Path

def test_criterion_1_valid_json():
    """Criterion 1: The file /app/report.json exists and is valid JSON."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found at /app/report.json"
    content = report_path.read_text()
    data = json.loads(content)
    assert isinstance(data, dict), "report.json must be a JSON object"

def test_criterion_2_total_requests():
    """Criterion 2: The key total_requests is the correct integer count of all log entries."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in data, "missing key 'total_requests'"
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"

def test_criterion_3_unique_ips():
    """Criterion 3: The key unique_ips is the correct integer count of distinct IP addresses seen."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "unique_ips" in data, "missing key 'unique_ips'"
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"

def test_criterion_4_top_path():
    """Criterion 4: The key top_path is the correct string URL path that appears most frequently."""
    data = json.loads(Path("/app/report.json").read_text())
    assert "top_path" in data, "missing key 'top_path'"
    assert data["top_path"] == "/index.html", f"expected top_path='/index.html', got {data['top_path']!r}"
