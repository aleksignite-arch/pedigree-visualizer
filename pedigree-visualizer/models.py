from dataclasses import dataclass, field
from enum import Enum
import uuid

@dataclass
class Family:
    id: str
    parent1_id: str
    parent2_id: str
    father_id: list[str] = field(default_factory=list)
    mother_id: list[str] = field(default_factory=list)
    children_ids: list[str] = field(default_factory=list)


class InheritanceType(Enum):
    AUTOSOMAL_DOMINANT = "Аутосомно-доминантный"
    AUTOSOMAL_RECESSIVE = "Аутосомно-рецессивный"
    X_LINKED_DOMINANT = "X-сцепленный доминантный"
    X_LINKED_RECESSIVE = "X-сцепленный рецессивный"
    Y_LINKED = "Y-сцепленный"
    MITOCHONDRIAL = "Митохондриальный"

@dataclass
class Pedigree:
    id: str
    name: str
    persons: dict[str, Person] = field(default_factory=dict)
    families: list[Family] = field(default_factory=list)
    proband_id: str | None = None

from dataclasses import dataclass
from enum import Enum


class Sex(Enum):
    M = "M"
    F = "F"

@dataclass
class Person:
    id: str
    name: str
    sex: Sex
    affected: bool = False
    deceased: bool = False
    notes: str = ""

def add_person(self, person: Person) -> str:
    if not person.id:
        person.id = str(uuid.uuid4())
    self.persons[person.id] = person
    if self.proband_id is None:
        self.proband_id = person.id
    return person.id

def add_family(self, family: Family) -> None:
    self.families.append(family)    