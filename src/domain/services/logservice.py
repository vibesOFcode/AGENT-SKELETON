"""Service for log metrics."""

from domain.schemas import GetLogStatsResponseSchema
from monitor.log_parser import (
    get_404_count,
    get_error_count,
    get_last_errors,
    get_most_visited_page,
    get_page_visit_count,
    get_unique_ip_count,
    parse_logs,
)


class LogService:
    """Service used to compute statistics from Apache logs."""

    def get_log_stats(self, log_path: str) -> GetLogStatsResponseSchema:
        """Read log file and return log statistics."""
        try:
            with open(log_path, encoding="utf-8") as log_file:
                log_content = log_file.read()
        except FileNotFoundError:
            log_content = ""

        entries = parse_logs(log_content)

        return GetLogStatsResponseSchema(
            error_count=get_error_count(entries),
            last_errors=get_last_errors(entries),
            most_visited_page=get_most_visited_page(entries),
            count_404=get_404_count(entries),
            unique_ip_count=get_unique_ip_count(entries),
            page_visit_count=get_page_visit_count(entries),
        )
