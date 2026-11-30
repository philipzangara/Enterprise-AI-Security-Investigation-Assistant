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
from typing import Any

from src.config import WORKSPACE_ID
from src.llm.factory import get_provider
from src.services.alert_service import get_recent_security_alerts
from src.services.alert_analysis_service import AlertAnalysisService

from src.services.normalize_alerts import normalize_alerts
from src.services.mitre_service import MitreService
from src.llm.openrouter_provider import OpenRouterProvider
from src.display import display_analysis

from pathlib import Path
from src.schemas.alert import Alert


def load_sample_alerts(sample_path: Path = Path("data/sample_alerts.json")) -> list[dict[str, Any]]:
    raw_json = sample_path.read_text(encoding="utf-8")
    data = json.loads(raw_json)
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        raise ValueError("Sample alerts JSON must contain a list of alert objects.")
    return data

def parse_args() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        prog="main.py",
        description=(
            "Enterprise AI Security Investigation Assistant v1.0 — ingest Microsoft Sentinel "
            "or sample alerts, enrich with MITRE ATT&CK context, and generate structured "
            "triage guidance with prompt-injection guardrails."
        ),
        epilog=(
            "Examples:\n"
            "  python main.py\n"
            "  python main.py --openrouter --model anthropic/claude-sonnet-5.5\n"
            "  python main.py --sample\n"
            "  python main.py --sample --openrouter --model anthropic/claude-sonnet-5.5 --json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--openrouter",
        action="store_true",
        help="Use OpenRouter cloud inference instead of the local LLM endpoint.",
    )

    parser.add_argument(
        "--model",
        type=str,
        default="anthropic/claude-sonnet-5.5",
        help="Use a cloud model and override the default LLM model identifier (e.g., anthropic/claude-sonnet-5.5).",
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Output investigation results as JSON"
    )

    parser.add_argument(
        "--sample",
        action="store_true",
        help="Run using built-in sample alerts from data/sample_alerts.json (no Azure workspace required).",
    )



    return parser.parse_args()

def main() -> None:

    args = parse_args()
    if args.openrouter:
        provider = OpenRouterProvider(model=args.model)
    else:
        provider = get_provider()

    mitre = MitreService()

    if args.sample:
        alerts = load_sample_alerts()
    else:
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