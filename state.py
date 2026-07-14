from typing import TypedDict, Literal
Department = Literal[
    "research",
    "coding",
    "finish"
]
class CEOState(TypedDict):
    """
    Shared state for the CEO graph.
    """
    user_query: str
    next_department: Department
    department_outputs: dict[str, str]
    iterations: int
    final_response: str