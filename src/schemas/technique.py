from dataclasses import dataclass

@dataclass(slots=True)
class Technique:
    id: str
    name: str
    tactics: list[str]
    description: str