"""This module defines process schemas."""

from pydantic import BaseModel


class ProcessSchema(BaseModel):
    pid: int
    name: str
    cpu_percent: float
    memory_percent: float


class GetTopProcessesResponseSchema(BaseModel):
    processes: list[ProcessSchema]
