from enum import Enum

class InheritanceType(Enum):
    AUTOSOMAL_DOMINANT = "Аутосомно-доминантный"
    AUTOSOMAL_RECESSIVE = "Аутосомно-рецессивный"
    X_LINKED_DOMINANT = "X-сцепленный доминантный"
    X_LINKED_RECESSIVE = "X-сцепленный рецессивный"
    Y_LINKED = "Y-сцепленный"
    MITOCHONDRIAL = "Митохондриальный"
