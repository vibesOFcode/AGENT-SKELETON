"""This module defines the process service."""

from domain.schemas import GetTopProcessesResponseSchema
from domain.schemas.process import ProcessSchema


class ProcessService:
    async def get_top_processes(self, monitor_task) -> GetTopProcessesResponseSchema:
        processes = [
            ProcessSchema(
                pid=p["pid"],
                name=p["name"],
                cpu_percent=round(p["cpu_percent"], 1),
                memory_percent=round(p["memory_percent"], 1),
            )
            for p in monitor_task.top_processes
        ]
        return GetTopProcessesResponseSchema(processes=processes)
