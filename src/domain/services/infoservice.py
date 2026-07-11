"""This module defines the static info service."""

import os
import platform
import socket

import psutil

from domain.schemas import GetStaticInfoResponseSchema


class InfoService:
    def get_static_info(self, monitor_task) -> GetStaticInfoResponseSchema:
        try:
            freq = psutil.cpu_freq()
            cpu_freq = round(freq.current, 1) if freq else 0.0
        except Exception:
            cpu_freq = 0.0

        ip_address = os.getenv("AGENT_IP") or socket.gethostbyname(socket.gethostname())
        return GetStaticInfoResponseSchema(
            hostname=socket.gethostname(),
            ip=ip_address,
            cpu_name=platform.processor(),
            cpu_cores=monitor_task.num_cores,
            cpu_freq_mhz=cpu_freq,
            ram_total=monitor_task.ram_total,
        )
