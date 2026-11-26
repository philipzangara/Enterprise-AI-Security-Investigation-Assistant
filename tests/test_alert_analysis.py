from src.schemas.alert_analysis import AlertAnalysis
import pytest


def test_model_validate_json():

    response = """
    {
        "summary":"test",
        "evidence":["one"],
        "conclusions":["two"],
        "first_triage_action":"review logs",
        "unknowns":["unknown"],
        "missing_information":["timestamp"]
    }
    """

    analysis = AlertAnalysis.model_validate_json(
        response
    )

    assert analysis.summary == "test"
    assert analysis.evidence == ["one"]
    assert analysis.conclusions == ["two"]
    assert analysis.first_triage_action == "review logs"
    assert analysis.unknowns == ["unknown"]
    assert analysis.missing_information == ["timestamp"]


def test_rejects_invalid_json():

    response = """
    {
        "summary":"test"
    }
    """

    with pytest.raises(Exception):
        AlertAnalysis.model_validate_json(
            response
        )