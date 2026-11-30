import json
from pathlib import Path

import pytest

from main import load_sample_alerts


def test_load_default_sample_alerts() -> None:
    alerts = load_sample_alerts()

    assert len(alerts) > 0
    assert all(isinstance(alert, dict) for alert in alerts)
    assert all(alert.get("AlertName") for alert in alerts)


def test_load_sample_alerts_from_custom_path(tmp_path: Path) -> None:
    sample_file = tmp_path / "custom_samples.json"
    payload = [
        {
            "alert_name": "Suspicious Sign-In Activity",
            "severity": "Medium",
            "status": "New",
            "provider": "Microsoft Sentinel",
            "timestamp": "2026-11-29T14:30:00Z",
            "alert_link": "https://portal.azure.com/example-alert",
            "description": "Multiple failed logins followed by success.",
            "techniques": ["T1110"],
            "accounts": ["jdoe"],
            "hosts": ["workstation-04"],
            "ips": ["198.51.100.24"],
        }
    ]
    sample_file.write_text(json.dumps(payload), encoding="utf-8")

    alerts = load_sample_alerts(sample_path=sample_file)

    assert len(alerts) == 1
    assert alerts[0]["alert_name"] == "Suspicious Sign-In Activity"
    assert alerts[0]["techniques"] == ["T1110"]
    assert alerts[0]["hosts"] == ["workstation-04"]


def test_load_sample_alerts_non_list_raises(tmp_path: Path) -> None:
    invalid_file = tmp_path / "invalid_samples.json"
    invalid_file.write_text(
        json.dumps({"alert_name": "Not a list"}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        load_sample_alerts(sample_path=invalid_file)