from models import Pedigree, InheritanceType, Sex
def check_autosomal_dominant(pedigree: Pedigree) -> bool:
    for family in pedigree.families:
        p1 = pedigree.persons[family.parent1_id]
        p2 = pedigree.persons[family.parent2_id]
        if not p1.affected and not p2.affected:
            for child_id in family.children_ids:
                if pedigree.persons[child_id].affected:
                    return False
        return True

def check_autosomal_recessive(pedigree:Pedigree) -> bool:
    for family in pedigree.families:
        p1 = pedigree.persons[family.parent1_id]
        p2 = pedigree.persons[family.parent2_id]
        if p1.affected and p2.affected:
            for child_id in family.children_ids:
                if not pedigree.persons[child_id].affected:
                    return False
        return True

def check_x_linked_recessive(pedigree: Pedigree) -> bool:
    for family in pedigree.families:
        p1 = pedigree.persons[family.parent1_id]
        p2 = pedigree.persons[family.parent2_id]
        father = p1 if p1.sex == Sex.M else (p2 if p2.sex == Sex.M else None)
        if father and father.affected:
            for child_id in family.children_ids:
                child = pedigree.persons[child_id]
                if child.sex == Sex.F and child.affected:
                    return False
    return True

def check_y_linked(pedigree: Pedigree) -> bool:
    for person in pedigree.persons.values():
        if person.affected and person.sex == Sex.F:
            return False
    for family in pedigree.families:
        father = None
        for pid in [family.parent1_id, family.parent2_id]:
            p = pedigree.persons[pid]
            if p.sex == Sex.M:
                father = p
                break
        if father and father.affected:
            for child_id in family.children_ids:
                child = pedigree.persons[child_id]
                if child.sex == Sex.M and not child.affected:
                    return False 
    return True

def analyze(pedigree: Pedigree) -> dict:
    checks = {
        InheritanceType.AUTOSOMAL_DOMINANT: check_autosomal_dominant(pedigree),
        InheritanceType.AUTOSOMAL_RECESSIVE: check_autosomal_recessive(pedigree),
        InheritanceType.X_LINKED_RECESSIVE: check_x_linked_recessive(pedigree),
        InheritanceType.Y_LINKED: check_y_linked(pedigree),
    }
    
    possible = [mode for mode, ok in checks.items() if ok]
    
    return {
        "possible_modes": possible,
        "best_mode": possible[0] if len(possible) == 1 else None,
        "evidence": _build_evidence(pedigree, possible)
    }