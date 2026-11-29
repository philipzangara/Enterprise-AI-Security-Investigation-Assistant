from pydantic import ValidationError

from src.soc_prompts import SOC_ANALYST_SYSTEM_PROMPT
from src.schemas.alert import Alert
from src.schemas.alert_analysis import AlertAnalysis
from src.services.mitre_service import MitreService
from src.llm.provider import LLMProvider


class AlertAnalysisService:
    """
    Generates structured security investigations from
    Sentinel alerts using MITRE enrichment and LLM analysis.
    """   

    def __init__(
        self,
        mitre: MitreService,
        provider: LLMProvider
    ) -> None:

        self.mitre = mitre
        self.provider = provider

    def analyze(
        self,
        alert: Alert
    ) -> AlertAnalysis | None:
        """
        Analyze a normalized alert and return a validated
        AlertAnalysis object.

        Returns None if the model produces invalid JSON.
        """

        techniques: list = []

        if alert.techniques:
            for item in alert.techniques:
                # Prevent None values from being added when a technique ID
                # cannot be resolved in the local ATT&CK dataset.
                technique = self.mitre.lookup(str(item))
                if technique:
                    techniques.append(technique)                

            mitre_context = "\n\n".join(
                f"""ID: {t.id}
Name: {t.name}
Tactics: {", ".join(t.tactics)}"""
                for t in techniques
                if t is not None
            )

        else:

            mitre_context = ""

        # replace sensitive information with tokens before sending it to the LLM
        replacements: dict[str, str] = {}

        for index, host in enumerate(
            alert.hosts,
            start=1
            ):
            replacements[host] = (
                f"HOST_{index:03d}"
            )

        for index, account in enumerate(
            alert.accounts,
            start=1
            ):
            replacements[account] = (
                f"USER_{index:03d}"
            )

        for index, ip in enumerate(
            alert.ips,
            start=1
            ):
            replacements[ip] = (
                f"IP_{index:03d}"
            )

        hosts = [
            replacements.get(
                host,
                host
            )
            for host in alert.hosts
            ]

        accounts = [
            replacements.get(
                account,
                account
            )
            for account in alert.accounts
            ]

        ips = [
            replacements.get(
                ip,
                ip
            )
            for ip in alert.ips
            ]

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

{", ".join(accounts)}

Hosts:

{", ".join(hosts)}

IPs:

{", ".join(ips)}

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

6. Missing Information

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
- Maximum 3 evidence items
- Maximum 3 conclusions
- Maximum 3 unknowns
- Maximum 3 missing_information items
- Keep each item under 100 characters
"""

        response = self.provider.chat(
            system_prompt=SOC_ANALYST_SYSTEM_PROMPT,
            user_prompt=prompt
        )

        # change the tokens back to the original hostnames, accounts, and IPs
        for original, token in replacements.items():
            response = response.replace(
            token,
            original
        )

        try:

            return AlertAnalysis.model_validate_json(
                response
            )

        except ValidationError:

            print(
                "Invalid JSON returned by model"
            )

            print(response)

            return None