from src.schemas.alert_analysis import AlertAnalysis


analysis = AlertAnalysis(
    summary="PowerShell execution detected",

    evidence=[
        "Host: dc1",
        "Account: aldovm"
    ],

    conclusions=[
        "PowerShell execution occurred"
    ],

    first_triage_action=
        "Review the process command line",

    unknowns=[
        "Exact command executed"
    ],

    missing_information=[
        "Command line",
        "Parent process"
    ]
)

print(analysis)
print(analysis.model_dump_json(indent=2))

response = """
{
  "summary":"PowerShell execution detected",
  "evidence":["Host: dc1"],
  "conclusions":["PowerShell was executed"],
  "first_triage_action":"Review command line",
  "unknowns":["Command not provided"],
  "missing_information":["ProcessCommandLine"]
}
"""

analysis = AlertAnalysis.model_validate_json(
    response
)

print(analysis.summary)

print(
    analysis.model_dump_json(
        indent=2
    )
)
