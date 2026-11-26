import argparse

from src.config import WORKSPACE_ID
from src.prompts import SOC_ANALYST_SYSTEM_PROMPT

from src.llm.factory import get_provider
from src.schemas.alert import Alert
from src.llm.provider import LLMProvider

from src.services.alert_service import (
    get_recent_security_alerts
)

from src.services.normalize_alerts import normalize_alerts
from src.services.mitre_service import MitreService
from src.llm.openrouter_provider import OpenRouterProvider
from src.schemas.alert_analysis import AlertAnalysis

test_alert = {
    "AlertName": "Test Alert",
    "AlertSeverity": "Medium",
    "Status": "New",
    "ProviderName": "Sentinel",
    "Description": "Testing",
    "Techniques": "[\"T1110.001\"]",
    "Entities": "[{\"Type\":\"host\",\"HostName\":\"linux-target-1\"},{\"Type\":\"ip\",\"Address\":\"80.94.92.179\"}]"
}

def parse_args() -> argparse.Namespace:

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--openrouter",
        action="store_true",
        help="Use OpenRouter instead of local llama"
    )

    parser.add_argument(
    "--model",
    type=str,
    default="anthropic/claude-sonnet-5.5"
)

    return parser.parse_args()

def analyze_alert(
    alert: Alert,
    mitre: MitreService,
    provider: LLMProvider
) -> None:

    techniques: list = []

    if alert.techniques:

        for item in alert.techniques:

            techniques.append(
                mitre.lookup(str(item))
            )

        mitre_context = "\n\n".join(
            f"""ID: {t.id}
                Name: {t.name}
                Tactics: {", ".join(t.tactics)}"""
                            for t in techniques
        )

    else:

        mitre_context = ""

    prompt = f"""
Analyze this security alert:

Alert Name: {alert.alert_name}

Severity: {alert.severity}

Status: {alert.status}

Provider: {alert.provider}

Description: {alert.description}

MITRE Technique Information:

{mitre_context}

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

Return ONLY valid JSON.

The JSON must exactly match this schema:

{{
  "summary": "string",
  "evidence": [
    "string"
  ],
  "conclusions": [
    "string"
  ],
  "first_triage_action": "string",
  "unknowns": [
    "string"
  ],
  "missing_information": [
    "string"
  ]
}}

Rules:
- Return JSON only.
- Do not include markdown.
- Do not use code fences.
- Do not include explanations before or after the JSON.
- Evidence must contain only observations explicitly present in the alert.
- Conclusions must be supported by the supplied data.
- Unknowns must contain items that cannot be determined from the alert.
- Missing_information must contain data needed for further investigation.
"""

    response = provider.chat(
        system_prompt=SOC_ANALYST_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    analysis = AlertAnalysis.model_validate_json(response)

    print("\n=== ANALYSIS ===\n")
    print(
    analysis.model_dump_json(
        indent=2
    )
)

def main() -> None:

    args = parse_args()
    if args.openrouter:
        provider = OpenRouterProvider(model=args.model)
    else:
        provider = get_provider()

    mitre = MitreService()

    alerts = get_recent_security_alerts(
        WORKSPACE_ID
    )

    normalized = normalize_alerts(
        alerts
    )

    for alert in normalized:

        analyze_alert(
            alert,
            mitre,
            provider
        )

if __name__ == "__main__":
    main()