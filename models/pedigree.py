from dataclasses import dataclass, field
from enum import Enum
from person import Person
from family import Family

@dataclass
class Pedigree:
    id: str
    name: str
    persons: dict[str, Person] = field(default_factory=dict)
    families: list[Family] = field(default_factory=list)
    proband_id: str | None = None