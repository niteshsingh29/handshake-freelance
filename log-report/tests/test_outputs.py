import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """Load and parse /app/report.json once for the value checks below."""
    assert REPORT_PATH.exists(), "no /app/report.json was produced"
    with REPORT_PATH.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must be a single JSON object"
    return data


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and parses as a single JSON object
    with exactly the three required keys."""
    assert REPORT_PATH.exists(), "no /app/report.json was produced"
    with REPORT_PATH.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must be a single JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"report.json must contain exactly the three required keys, got {sorted(data)}"
    )


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of request entries in the
    bundled access.log (6 non-empty lines)."""
    assert report.get("total_requests") == 6


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the count of distinct client IPs in the
    bundled access.log (192.168.0.1, 192.168.0.2, 10.0.0.5 -> 3)."""
    assert report.get("unique_ips") == 3


def test_top_path(report):
    """Criterion 4: top_path is the most frequently requested path in the
    bundled access.log (/index.html, requested 3 times)."""
    assert report.get("top_path") == "/index.html"
