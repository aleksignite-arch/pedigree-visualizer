import json
from models import Pedigree, Person, Family, Sex

def save_pedigree(pedigree: Pedigree, path: str):
    data = {
        "id": pedigree.id,
        "name": pedigree.name,
        "proband_id": pedigree.proband_id,
        "persons": [
            {"id": p.id, "name": p.name, "sex": p.sex.value,
             "affected": p.affected, "deceased": p.deceased, "notes": p.notes}
            for p in pedigree.persons.values()
        ],
        "families": [
            {"id": f.id, "parent1_id": f.parent1_id,
             "parent2_id": f.parent2_id, "children_ids": f.children_ids}
            for f in pedigree.families
        ]
    }
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_pedigree(path: str) -> Pedigree:
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)