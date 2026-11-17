from src.services.log_analytics import run_kql_query


def get_recent_security_alerts(
    workspace_id: str,
    limit: int = 5
):
    query = f"""
    SecurityAlert
    | sort by TimeGenerated desc
    | take {limit}
    """

    return run_kql_query(
        workspace_id,
        query
    )