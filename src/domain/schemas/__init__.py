from pydantic import BaseModel

from .cpu import GetCpuCoreResponseSchema, GetCpuResponseSchema
from .disk import GetDiskResponseSchema
from .info import GetStaticInfoResponseSchema
from .log import GetLogStatsResponseSchema, LogEntrySchema
from .process import GetTopProcessesResponseSchema, ProcessSchema
from .ram import GetRamResponseSchema


class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "ExceptionResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetCpuResponseSchema",
    "GetDiskResponseSchema",
    "GetLogStatsResponseSchema",
    "GetRamResponseSchema",
    "GetStaticInfoResponseSchema",
    "GetTopProcessesResponseSchema",
    "LogEntrySchema",
    "ProcessSchema",
]
