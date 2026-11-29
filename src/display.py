from src.schemas.alert import Alert
from src.schemas.alert_analysis import AlertAnalysis


def _print_section(
    title: str,
    items: list[str]
    ) -> None:

    print(f"\n{title}")
    print("-" * len(title))

    for item in items:
        print(f"• {item}")


def display_analysis(
    alert: Alert,
    analysis: AlertAnalysis
    ) -> None:

    print("\n" + "=" * 60)

    print(
        f"ALERT: {alert.alert_name}"
    )

    print("=" * 60)

    print(f"\nSeverity : {alert.severity}")
    print(f"Status   : {alert.status}")
    print(f"Provider : {alert.provider}")

    if alert.hosts:
        _print_section(
            "HOSTS",
            alert.hosts
        )

    if alert.accounts:
        _print_section(
            "ACCOUNTS",
            alert.accounts
        )

    if alert.ips:
        _print_section(
            "IPS",
            alert.ips
        )

    if alert.techniques:
        _print_section(
            "TECHNIQUES",
            alert.techniques
        )

    print("\nSUMMARY")
    print("-------")
    print(analysis.summary)

    _print_section(
        "EVIDENCE",
        analysis.evidence
    )

    _print_section(
        "CONCLUSIONS",
        analysis.conclusions
    )

    print("\nFIRST TRIAGE ACTION")
    print("-------------------")
    print(
        analysis.first_triage_action
    )

    _print_section(
        "UNKNOWNS",
        analysis.unknowns
    )

    _print_section(
        "MISSING INFORMATION",
        analysis.missing_information
    )

    print()