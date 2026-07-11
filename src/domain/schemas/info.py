"""This module defines static info schemas."""

from pydantic import BaseModel


class GetStaticInfoResponseSchema(BaseModel):
    hostname: str
    ip: str
    cpu_name: str
    cpu_cores: int
    cpu_freq_mhz: float
    ram_total: int
