"""This module defines API routes for RAM data."""

from fastapi import APIRouter, Request

from domain.schemas import ExceptionResponseSchema, GetRamResponseSchema
from domain.services import RamService

ram_router = APIRouter()


@ram_router.get(
    "/usage",
    response_model=GetRamResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_ram(request: Request) -> GetRamResponseSchema:
    return await RamService().get_ram(request.app.state.monitortask)
