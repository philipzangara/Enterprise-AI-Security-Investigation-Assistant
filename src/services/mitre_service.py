import json
from pathlib import Path


class MitreService:

    def __init__(self) -> None:

        path = Path(
            "data/mitre/techniques.json"
        )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            techniques = json.load(f)

        self.techniques = {
            t["id"]: t
            for t in techniques
        }

    def lookup(
        self,
        technique_id: str
    ) -> dict | None:

        return self.techniques.get(
            technique_id
        )