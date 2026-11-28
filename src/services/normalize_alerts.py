"""
Normalize Sentinel alert records into a consistent Alert schema.

Sentinel alert fields and entities may be missing, malformed,
or returned as JSON strings, so normalization is required
before enrichment and analysis.
"""

from datetime import datetime
from typing import Any
import json
from src.schemas.alert import Alert

def normalize_alert(alert: dict[str, Any]) -> Alert:
    """
    Convert a raw Sentinel alert into a normalized Alert object.
    """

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

    # Sentinel may return ATT&CK techniques as a JSON string.
    if (alert.get("Techniques")):
        raw_techniques = alert.get("Techniques")

        if isinstance(raw_techniques, str):
            techniques.extend(json.loads(raw_techniques))

    entities: list[dict[str, object]] = []
    accounts: list[str] = []

    raw_entities = alert.get("Entities")

    # Entity collections arrive as JSON strings and must be parsed
    # before extracting hosts, accounts, and IP addresses.
    if isinstance(raw_entities, str) and raw_entities.strip():

        try:
            entities = json.loads(raw_entities)
        except json.JSONDecodeError:
            print(
                f"Invalid Entities JSON: "
                f"{repr(raw_entities)}"
            )

        # Normalize mixed Sentinel entity types into simple lists.
        for item in entities:
            entity_type = str(
                item.get("Type", "")
            ).lower()

            if entity_type == "host":
                hosts.append(str(item["HostName"]))

            elif entity_type == "ip":
                ips.append(str(item["Address"])) 
            elif entity_type == "account":
                account_name = item.get("AccountName")
                if account_name is not None and account_name != "":
                    accounts.append(str(account_name))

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
        alert_link=alert_link,
        accounts=accounts
    )


def normalize_alerts(alerts: list[dict[str, Any]]) -> list:
    """
    Normalize a collection of Sentinel alerts.
    """
    return [normalize_alert(alert) for alert in alerts]
