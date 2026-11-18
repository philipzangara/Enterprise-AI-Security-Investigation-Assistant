from datetime import datetime
from typing import Any
from src.schemas.alert import Alert

def normalize_alert(alert: dict[str, Any]) -> Alert:

    timestamp = alert.get("TimeGenerated")

    if isinstance(timestamp, datetime):
        alert_timestamp = timestamp
    else:
        alert_timestamp = datetime.min

    alert_name = str(alert.get("AlertName", ""))
    severity = str(alert.get("AlertSeverity", ""))
    status = str(alert.get("Status", ""))
    provider = str(alert.get("ProviderName", ""))
    description = str(alert.get("Description", ""))  
    techniques: list[str] = []
    hosts: list[str] = []
    ips: list[str] = []
    alert_link = str(alert.get("AlertLink", ""))  

    return Alert(
        timestamp=alert_timestamp,
        alert_name=alert_name,
        severity=severity,
        status=status,
        provider=provider,
        description=description,
        techniques=techniques,
        hosts=hosts,
        ips=ips,
        alert_link=alert_link
    )


def normalize_alerts(alerts):
    return [normalize_alert(alert) for alert in alerts]
