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

#alert = normalize_alert(test_alert)

#print(alert)

#exit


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

    MITRE Techniques:
    {", ".join(alert.techniques)}

    Accounts:
    {", ".join(alert.accounts)}

    Hosts:
    {", ".join(alert.hosts)}

    IPs:
    {", ".join(alert.ips)}

    Provide:

    1. Summary

    2. Observed Evidence
    Only use information present in the alert.

    3. Conclusions

    Only make conclusions directly supported
    by the supplied alert data.

    Do not infer the initial compromise
    mechanism unless explicitly stated.

    4. Recommended First Triage Action

    5. Unknowns
    Explicitly state what cannot be determined from the alert.

    6. MIssing Information
    """

    print("\n=== ALERT ===")
    print(alert.alert_name)
    print(alert.severity)
    print(alert.status)
    print(alert.provider)
    print(alert.description)
    print(alert.techniques)
    print(alert.accounts)
    print(alert.hosts)
    print(alert.ips)


    analysis = provider.chat(
    system_prompt=SOC_ANALYST_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    print("\n=== ANALYSIS ===")
    print(analysis)


