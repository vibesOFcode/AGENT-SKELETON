"""This module defines RAM schemas."""

from pydantic import BaseModel


class GetRamResponseSchema(BaseModel):
    total: float
    used: float
    percent: float
