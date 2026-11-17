from datetime import timedelta

from azure.identity import DefaultAzureCredential
from azure.monitor.query import LogsQueryClient, LogsQueryResult



def run_kql_query(
    workspace_id: str,
    query: str,
    days: int = 30
    ) -> list[dict]:
    """
    Execute a KQL query against a Log Analytics Workspace and
    return a list of Python dictionaries.
    """

    credential = DefaultAzureCredential()
    client = LogsQueryClient(credential)

    response = client.query_workspace(
        workspace_id=workspace_id,
        query=query,
        timespan=timedelta(days=days)
    )

    if not isinstance(response, LogsQueryResult):
        return []

    results = []

    for table in response.tables:

        # Handle SDK versions where columns are strings
        columns = [
            col if isinstance(col, str) else col.name
            for col in table.columns
        ]

        for row in table.rows:
            results.append(dict(zip(columns, row)))

    return results