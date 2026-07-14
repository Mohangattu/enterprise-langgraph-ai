"""
registry.py

Registry for all departments in the AI Organization.
"""

from dataclasses import dataclass
from typing import Callable

from departments.research.graph import research_graph
from departments.coding.graph import coding_graph


@dataclass(frozen=True)
class DepartmentCard:
    """
    Metadata describing a department.
    """
    name: str
    description: str
    graph: Callable


DEPARTMENTS = {
    "research": DepartmentCard(
        name="research",
        description="Handles research, technical explanations, documentation, architecture discussions, and technology comparisons.",
        graph=research_graph,
    ),
    "coding": DepartmentCard(
        name="coding",
        description="Handles Python programming, Java programming, debugging, code generation, optimization, and refactoring.",
        graph=coding_graph,
    ),
}


def get_department(name: str):
    """
    Return the compiled graph for a department.
    """
    return DEPARTMENTS[name].graph


def get_department_descriptions() -> str:
    """
    Returns formatted department descriptions for the CEO prompt.
    """
    return "\n".join(
        f"- {department.name}: {department.description}"
        for department in DEPARTMENTS.values()
    )


def list_departments() -> list[str]:
    """
    Returns all registered department names.
    """
    return list(DEPARTMENTS.keys())