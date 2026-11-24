import json
import requests


MITRE_URL = (
    "https://raw.githubusercontent.com/mitre/cti/master/"
    "enterprise-attack/enterprise-attack.json"
)


def get_attack_id(external_references):
    """Extract ATT&CK technique ID (e.g. T1059)."""
    for ref in external_references:
        if ref.get("source_name") == "mitre-attack":
            return ref.get("external_id")
    return None


def extract_techniques(data):
    techniques = []

    for obj in data.get("objects", []):
        if obj.get("type") != "attack-pattern":
            continue

        attack_id = get_attack_id(
            obj.get("external_references", [])
        )

        if not attack_id:
            continue

        tactics = []

        for phase in obj.get("kill_chain_phases", []):
            if phase.get("kill_chain_name") == "mitre-attack":
                tactics.append(phase.get("phase_name"))

        techniques.append(
            {
                "id": attack_id,
                "name": obj.get("name", ""),
                "tactic": tactics,
                "description": obj.get("description", ""),
            }
        )

    return techniques


def main():
    print("Downloading MITRE ATT&CK dataset...")

    response = requests.get(MITRE_URL, timeout=60)
    response.raise_for_status()

    data = response.json()

    techniques = extract_techniques(data)

    with open("mitre_attack_slim.json", "w", encoding="utf-8") as f:
        json.dump(techniques, f, indent=2, ensure_ascii=False)

    print(
        f"Exported {len(techniques)} techniques "
        f"to mitre_attack_slim.json"
    )


if __name__ == "__main__":
    main()