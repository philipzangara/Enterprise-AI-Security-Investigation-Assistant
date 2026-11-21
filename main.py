from src.config import WORKSPACE_ID
from src.prompts import SOC_ANALYST_SYSTEM_PROMPT

from src.llm.factory import get_provider

from src.services.alert_service import (
    get_recent_security_alerts
)

from src.services.normalize_alerts import normalize_alerts

from src.services.normalize_alerts import normalize_alert

test_alert = {
    "AlertName": "Test Alert",
    "AlertSeverity": "Medium",
    "Status": "New",
    "ProviderName": "Sentinel",
    "Description": "Testing",
    "Techniques": "[\"T1110.001\"]",
    "Entities": "[{\"Type\":\"host\",\"HostName\":\"linux-target-1\"},{\"Type\":\"ip\",\"Address\":\"80.94.92.179\"}]"
}

alert = normalize_alert(test_alert)

print(alert)

exit


provider = get_provider()

alerts = get_recent_security_alerts(WORKSPACE_ID)
normalized = normalize_alerts(alerts)

for alert in normalized:

    prompt = f"""
    Analyze this security alert:

    Alert Name: {alert.alert_name}
    Severity: {alert.severity}
    Status: {alert.status}
    Provider: {alert.provider}
    Description: {alert.description}

    Provide:
    - Summary
    - Possible cause
    - First triage action
    """

    analysis = provider.chat(
    system_prompt=SOC_ANALYST_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    print("\n=== ALERT ===")
    print(alert.alert_name)
    print("\n=== ANALYSIS ===")
    print(analysis)

