from src.services.normalize_alerts import normalize_alert


def test_extracts_hosts_ips_accounts_and_techniques():

    alert = {
        "AlertName": "Test Alert",
        "Techniques": '["T1110"]',
        "Entities": """
        [
            {
                "Type":"host",
                "HostName":"server01"
            },
            {
                "Type":"ip",
                "Address":"1.2.3.4"
            },
            {
                "Type":"account",
                "AccountName":"admin"
            }
        ]
        """
    }

    normalized = normalize_alert(
        alert
    )

    assert normalized.techniques == [
        "T1110"
    ]

    assert normalized.hosts == [
        "server01"
    ]

    assert normalized.ips == [
        "1.2.3.4"
    ]

    assert normalized.accounts == [
        "admin"
    ]