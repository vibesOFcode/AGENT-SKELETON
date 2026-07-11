"""This module defines API routes for static info."""

from fastapi import APIRouter, Request

from domain.schemas import ExceptionResponseSchema, GetStaticInfoResponseSchema
from domain.services import InfoService

info_router = APIRouter()


@info_router.get(
    "/",
    response_model=GetStaticInfoResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_static_info(request: Request) -> GetStaticInfoResponseSchema:
    return InfoService().get_static_info(request.app.state.monitortask)
