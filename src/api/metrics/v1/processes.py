"""This module defines API routes for process data."""

from fastapi import APIRouter, Request

from domain.schemas import ExceptionResponseSchema, GetTopProcessesResponseSchema
from domain.services import ProcessService

processes_router = APIRouter()


@processes_router.get(
    "/top",
    response_model=GetTopProcessesResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_top_processes(request: Request) -> GetTopProcessesResponseSchema:
    return await ProcessService().get_top_processes(request.app.state.monitortask)
