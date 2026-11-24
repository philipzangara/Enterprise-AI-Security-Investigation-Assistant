import json
from pathlib import Path


from src.schemas.technique import Technique


class MitreService:

    def __init__(self) -> None:

        with open(
            "data/mitre/techniques.json",
            "r",
            encoding="utf-8"
        ) as f:

            raw = json.load(f)

        self.techniques = {}

        for item in raw:

            technique = Technique(
                id=item["id"],
                name=item["name"],
                tactics=item["tactic"],
                description=item["description"]
            )

            self.techniques[item["id"]] = technique

    def lookup(
        self,
        technique_id: str
    ) -> Technique | None:

        return self.techniques.get(
            technique_id
        )