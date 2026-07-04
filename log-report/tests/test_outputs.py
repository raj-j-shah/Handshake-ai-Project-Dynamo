import json
from pathlib import Path

def test_criterion_1():
    """Criterion 1: A file named `report.json` is created in the working directory."""
    assert Path("/workspace/report.json").exists(), "no report.json found"

def test_criterion_2():
    """Criterion 2: The file contains a JSON object with the following keys: total_requests, unique_ips, top_path."""
    with open("/workspace/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected total_requests to be 6"
    assert data.get("unique_ips") == 3, f"Expected unique_ips to be 3"
    assert data.get("top_path") == "/index.html", f"Expected top_path to be /index.html"
