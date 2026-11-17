from src.config import WORKSPACE_ID
from src.prompts import SOC_ANALYST_SYSTEM_PROMPT

from src.llm.factory import get_provider

from src.services.alert_service import (
    get_recent_security_alerts
)

from src.normalize_alerts import normalize_alerts


provider = get_provider()

alerts = get_recent_security_alerts(WORKSPACE_ID)
normalized = normalize_alerts(alerts)

for alert in normalized:

    prompt = f"""
    Analyze this security alert:

    Alert Name: {alert['alert_name']}
    Severity: {alert['severity']}
    Status: {alert['status']}
    Provider: {alert['provider']}
    Description: {alert['description']}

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
    print(alert["alert_name"])
    print("\n=== ANALYSIS ===")
    print(analysis)

