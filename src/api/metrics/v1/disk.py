"""This module defines API routes for disk data."""

from fastapi import APIRouter, Request

from domain.schemas import ExceptionResponseSchema, GetDiskResponseSchema
from domain.services import DiskService

disk_router = APIRouter()


@disk_router.get(
    "/usage",
    response_model=GetDiskResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_disk(request: Request) -> GetDiskResponseSchema:
    return await DiskService().get_disk(request.app.state.monitortask)
