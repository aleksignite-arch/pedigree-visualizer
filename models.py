from dataclasses import dataclass, field
from enum import Enum

class Sex(Enum):
    M = "M"
    F = "F"

class InheritanceType(Enum):
    AUTOSOMAL_DOMINANT = "Аутосомно-доминантный"
    AUTOSOMAL_RECESSIVE = "Аутосомно-рецессивный"
    X_LINKED_DOMINANT = "X-сцепленный доминантный"
    X_LINKED_RECESSIVE = "X-сцепленный рецессивный"
    Y_LINKED = "Y-сцепленный"
    MITOCHONDRIAL = "Митохондриальный"

@dataclass
class Person:
    id: str
    name: str
    sex: Sex
    affected: bool = False
    deceased: bool = False
    notes: str = ""

@dataclass
class Family:
    id: str
    parent1_id: str
    parent2_id: str
    children_ids: list[str] = field(default_factory=list)

@dataclass
class Pedigree:
    id: str
    name: str
    persons: dict[str, Person] = field(default_factory=dict)
    families: list[Family] = field(default_factory=list)
    proband_id: str | None = None
