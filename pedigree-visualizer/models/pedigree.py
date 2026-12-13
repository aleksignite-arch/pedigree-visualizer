from dataclasses import dataclass, field
from enum import Enum
from person import Person
from family import Family
import uuid


@dataclass
class Pedigree:
    id: str
    name: str
    persons: dict[str, Person] = field(default_factory=dict)
    families: list[Family] = field(default_factory=list)
    proband_id: str | None = None

def add_person(self, person: Person) -> str:
    if not person.id:
        person.id = str(uuid.uuid4())
    self.persons[person.id] = person
    if self.proband_id is None:
        self.proband_id = person.id
    return person.id

def add_family(self, family: Family) -> None:
    self.families.append(family)    
