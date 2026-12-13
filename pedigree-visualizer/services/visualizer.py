from graphviz import Digraph
from models import Pedigree, Sex

def render_pedigree(pedigree: Pedigree, output_path: str = "pedigree") -> str:
    dot = Digraph(format='png')
    dot.attr(rankdir='TB')
    
    for person in pedigree.persons.values():
        shape = 'box' if person.sex == Sex.M else 'circle'
        fillcolor = 'black' if person.affected else 'white'
        fontcolor = 'white' if person.affected else 'black'
        
        dot.node(
            person.id,
            label=person.name,
            shape=shape,
            style='filled',
            fillcolor=fillcolor,
            fontcolor=fontcolor
        )
    
    for family in pedigree.families:
        dot.edge(family.parent1_id, family.parent2_id, style='dashed', dir='none')
        for child_id in family.children_ids:
            dot.edge(family.parent1_id, child_id)
            dot.edge(family.parent2_id, child_id)
    
    output_file = dot.render(output_path, cleanup=True)
    return output_file