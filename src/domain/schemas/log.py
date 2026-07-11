"""Schemas for log metrics."""

from pydantic import BaseModel


class LogEntrySchema(BaseModel):
    """Schema for one parsed log entry."""

    ip: str
    date: str
    method: str
    page: str
    status: int


class GetLogStatsResponseSchema(BaseModel):
    """Schema for log statistics response."""

    error_count: int
    last_errors: list[LogEntrySchema]
    most_visited_page: str
    count_404: int
    unique_ip_count: int
    page_visit_count: dict
