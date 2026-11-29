"""
Entry point for the Enterprise AI SOC Assistant.

Workflow:
    Sentinel Alerts
        ↓
    Normalize Alerts
        ↓
    MITRE Enrichment
        ↓
    LLM Analysis
        ↓
    Pydantic Validation
"""

import argparse
import json
from datetime import datetime

from src.config import WORKSPACE_ID
from src.llm.factory import get_provider
from src.services.alert_service import get_recent_security_alerts
from src.services.alert_analysis_service import AlertAnalysisService

from src.services.normalize_alerts import normalize_alerts
from src.services.mitre_service import MitreService
from src.llm.openrouter_provider import OpenRouterProvider
from src.display import display_analysis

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

    parser.add_argument(
        "--json",
        action="store_true",
        help="Output investigation results as JSON"
    )

    return parser.parse_args()

def main() -> None:

    args = parse_args()
    if args.openrouter:
        provider = OpenRouterProvider(model=args.model)
    else:
        provider = get_provider()

    mitre = MitreService()

    alerts = get_recent_security_alerts(WORKSPACE_ID)

    normalized = normalize_alerts(alerts)

    analyzer = AlertAnalysisService(
    mitre=mitre,
    provider=provider
    )

    json_results: list[dict] = []
    for alert in normalized:

        analysis = analyzer.analyze(alert)

        if not analysis:
            continue

        output = {
        "alert_name": alert.alert_name,
        "hosts": alert.hosts,
        "ips": alert.ips,
        "accounts": alert.accounts,
        "techniques": alert.techniques,
        "analysis": analysis.model_dump()
        }
        
        if args.json:
            json_results.append(output)

        else:
            display_analysis(
            alert,
            analysis
            )
    
    if args.json:

        output = {
        "generated_at": datetime.utcnow().isoformat(),
        "alert_count": len(json_results),
        "investigations": json_results
        }

        print(
            json.dumps(
                json_results,
                indent=2
                )
            )  

if __name__ == "__main__":
    main()