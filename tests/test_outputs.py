import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    """Load the JSON report the agent must write to /app/report.json.

    Existence + valid-JSON-object are preconditions shared by every criterion,
    not a separate success criterion of their own.
    """
    assert REPORT.exists(), "report.json was not created at /app/report.json"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"
    return data


def test_total_requests():
    """instruction.md criterion 1: `total_requests` = the total number of request lines in the log (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """instruction.md criterion 2: `unique_ips` = the number of distinct client IP addresses (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """instruction.md criterion 3: `top_path` = the single most-frequently-requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html"
