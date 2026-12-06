from dataclasses import dataclass, field

@dataclass
class Family:
    id: str
    parent1_id: str
    parent2_id: str
    father_id: list[str] = field(default_factory=list)
    mother_id: list[str] = field(default_factory=list)
    children_ids: list[str] = field(default_factory=list)