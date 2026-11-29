from dataclasses import dataclass, field
from enum import Enum

class Sex(Enum):
    M = "M"
    F = "F"

class InheritanceType(Enum):
    Autosomal_dominant = "Аутосомно-доминантный тип"
    Autosomal_recessive = "Аутосомно-рецессивный тип"
    X_linked_dominant = "X-сцепленный доминантный тип"
    X_linked_recessive = "X-сцепленный рецессивный тип"
    Mitochondrial = "Митохондриальный тип"
    Y-linked = "Y-сцепленный тип"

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
    parent1_id = str
    parent2_id = str
    children_ids = list[str] = field(default_factory=list)

@dataclass
class Pedigree:
    id: str
    name: str
    persons: dict[str, Person] = field(default_factory=dict)
    families: list[Family] = field(default_factory=list)
    proband_id: str | None = None
