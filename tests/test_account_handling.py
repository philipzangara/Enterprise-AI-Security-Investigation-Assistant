from src.services.normalize_alerts import normalize_alert


def test_account_without_name():

    alert = {
        "Entities": """
        [
            {
                "Type":"account"
            }
        ]
        """
    }

    normalized = normalize_alert(
        alert
    )

    assert normalized.accounts == []