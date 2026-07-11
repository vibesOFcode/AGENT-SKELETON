"""API routes for log metrics."""

from fastapi import APIRouter

from domain.schemas import ExceptionResponseSchema, GetLogStatsResponseSchema
from domain.services import LogService

log_router = APIRouter()

# LOG_PATH = "/var/log/apache2/access.log"
LOG_PATH = "fake.log"  # For testing purposes, use a fake log file


@log_router.get(
    "/stats",
    response_model=GetLogStatsResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
def get_log_stats() -> GetLogStatsResponseSchema:
    """Return statistics extracted from Apache logs."""
    return LogService().get_log_stats(LOG_PATH)
