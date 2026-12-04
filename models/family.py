from dataclasses import dataclass, field

@dataclass
class Family:
    id: str
    parent1_id: str
    parent2_id: str
    children_ids: list[str] = field(default_factory=list)