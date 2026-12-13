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