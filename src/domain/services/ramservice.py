"""This module defines the RAM service."""

from domain.schemas import GetRamResponseSchema


class RamService:
    async def get_ram(self, monitor_task) -> GetRamResponseSchema:
        return GetRamResponseSchema(
            total=monitor_task.ram_total,
            used=monitor_task.ram_used,
            percent=monitor_task.ram_percent,
        )
