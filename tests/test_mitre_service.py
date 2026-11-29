from src.services.mitre_service import MitreService


def test_lookup_t1110():

    mitre = MitreService()

    technique = mitre.lookup(
        "T1110"
    )

    assert technique is not None
    assert technique.id == "T1110"
    assert technique.name == "Brute Force"


def test_lookup_invalid_technique():

    mitre = MitreService()

    technique = mitre.lookup(
        "NOT-REAL"
    )

    assert technique is None


def test_t1110_contains_tactics():

    mitre = MitreService()

    technique = mitre.lookup(
        "T1110"
    )

    assert technique is not None
    assert len(technique.tactics) > 0

def test_lookup_missing_technique():
    
    mitre = MitreService()
    
    technique = mitre.lookup(
        "T9999"
    )

    assert technique is None
