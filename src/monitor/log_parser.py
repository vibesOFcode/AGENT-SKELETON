"""This module defines functions to parse Apache log files."""

import re
from collections import Counter

LOG_PATTERN = re.compile(
    r"(?P<ip>\S+) \S+ \S+ \[(?P<date>[^\]]+)\] "
    r'"(?P<method>\S+) (?P<page>\S+) \S+" '
    r"(?P<status>\d{3}) \S+"
)


def parse_logs(log_content: str) -> list[dict]:
    """Parse raw log content and return a list of parsed entries."""
    entries = []
    for line in log_content.splitlines():
        match = LOG_PATTERN.match(line)
        if match:
            entries.append(
                {
                    "ip": match.group("ip"),
                    "date": match.group("date"),
                    "method": match.group("method"),
                    "page": match.group("page"),
                    "status": int(match.group("status")),
                }
            )
    return entries


def get_error_count(entries: list[dict]) -> int:
    """Return the number of errors (status >= 400)."""
    return sum(1 for e in entries if e["status"] >= 400)


def get_last_errors(entries: list[dict], n: int = 5) -> list[dict]:
    """Return the last n error entries."""
    errors = [e for e in entries if e["status"] >= 400]
    return errors[-n:]


def get_most_visited_page(entries: list[dict]) -> str:
    """Return the most visited page."""
    if not entries:
        return ""
    pages = [e["page"] for e in entries]
    return Counter(pages).most_common(1)[0][0]


def get_page_visit_count(entries: list[dict]) -> dict:
    """Return visit count for each page."""
    pages = [e["page"] for e in entries]
    return dict(Counter(pages))


def get_unique_ip_count(entries: list[dict]) -> int:
    """Return the number of unique IPs."""
    return len({e["ip"] for e in entries})


def get_404_count(entries: list[dict]) -> int:
    """Return the number of 404 errors."""
    return sum(1 for e in entries if e["status"] == 404)
