import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground-truth values computed independently from access.log.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load():
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Criterion 1: report.json total_requests equals the number of request lines in access.log."""
    assert _load()["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """Criterion 2: report.json unique_ips equals the number of distinct client IPs in access.log."""
    assert _load()["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path():
    """Criterion 3: report.json top_path is the most-requested path in access.log."""
    assert _load()["top_path"] == EXPECTED_TOP_PATH
