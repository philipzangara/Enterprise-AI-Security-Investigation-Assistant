"""
Normalized Sentinel alert representation.
"""

from datetime import datetime
from dataclasses import dataclass


@dataclass(slots=True)
class Alert:
    timestamp: datetime

    alert_name: str
    severity: str
    status: str
    provider: str
    description: str

    techniques: list[str]
    hosts: list[str]
    ips: list[str]

    alert_link: str

    accounts: list[str]