from typing import Annotated, Literal, TypedDict

from langgraph.graph.message import add_messages
ResearchAgent = Literal[
    "web",
    "documentation",
    "finish"
]
class ResearchState(TypedDict):
    query: str
    messages: Annotated[list, add_messages]
    current_draft: str
    next_agent: ResearchAgent
    iterations: int
    final_output: str