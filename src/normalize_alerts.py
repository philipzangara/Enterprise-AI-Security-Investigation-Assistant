def normalize_alert(raw_alert):
    return {
        "alert_name": raw_alert.get("AlertName"),
        "severity": raw_alert.get("AlertSeverity"),
        "status": raw_alert.get("Status"),
        "description": raw_alert.get("Description"),
        "provider": raw_alert.get("ProviderName"),
        "timestamp": raw_alert.get("TimeGenerated").isoformat()
        if raw_alert.get("TimeGenerated")
        else None
    }


def normalize_alerts(alerts):
    return [normalize_alert(alert) for alert in alerts]
