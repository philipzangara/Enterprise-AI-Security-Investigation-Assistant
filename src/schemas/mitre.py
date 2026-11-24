from dataclasses import dataclass

@dataclass(slots=True)
class Mitre:
    id: str
    name: str
    tactic: str
    description: str