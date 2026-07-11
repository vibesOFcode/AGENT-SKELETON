"""This module defines a `MonitorTask` class for monitoring metrics on a host."""

import contextlib
import os
import time

import psutil


class MonitorTask:
    """A class for monitoring metrics."""

    interval: int
    cpu_percent: list[float]
    num_cores: int

    def __init__(self) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_cores = psutil.cpu_count(logical=False)
        self.cpu_percent = [0] * self.num_cores

        self.ram_total = 0.0
        self.ram_used = 0.0
        self.ram_percent = 0.0

        self.disk_total = 0.0
        self.disk_used = 0.0
        self.disk_percent = 0.0

        self.top_processes = []

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.cpu_percent = psutil.cpu_percent(percpu=True)

            ram = psutil.virtual_memory()
            self.ram_total = ram.total
            self.ram_used = ram.used
            self.ram_percent = ram.percent

            disk = psutil.disk_usage(os.path.abspath(os.sep))
            self.disk_total = disk.total
            self.disk_used = disk.used
            self.disk_percent = disk.percent

            # Top processes
            processes = []
            for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
                with contextlib.suppress(psutil.NoSuchProcess, psutil.AccessDenied):
                    processes.append(proc.info)
            self.top_processes = sorted([p for p in processes if p["cpu_percent"] is not None], key=lambda x: x["cpu_percent"], reverse=True)[:10]

            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
