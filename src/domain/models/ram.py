"""
This module defines the RAM model.
"""

from dataclasses import dataclass


@dataclass
class Ram:
    """Class representing RAM usage."""

    total: float
    used: float
    percent: float
