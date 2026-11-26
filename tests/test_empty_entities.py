from src.services.normalize_alerts import normalize_alert


def test_empty_entities_string():

    alert = {
        "AlertName": "Test Alert",
        "Entities": ""
    }

    normalized = normalize_alert(
        alert
    )

    assert normalized.hosts == []
    assert normalized.ips == []
    assert normalized.accounts == []