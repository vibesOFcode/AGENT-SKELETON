"""This module defines the disk service."""

from domain.schemas import GetDiskResponseSchema


class DiskService:
    async def get_disk(self, monitor_task) -> GetDiskResponseSchema:
        return GetDiskResponseSchema(
            total=monitor_task.disk_total,
            used=monitor_task.disk_used,
            percent=monitor_task.disk_percent,
        )
