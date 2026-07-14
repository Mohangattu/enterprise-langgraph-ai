from typing import Annotated, Literal, TypedDict

from langgraph.graph.message import add_messages
CodingAgent = Literal[
    "python",
    "java",
    "finish"
]

class CodingState(TypedDict):

    query: str

    messages: Annotated[list, add_messages]

    current_draft: str

    next_agent: CodingAgent

    iterations: int

    final_output: str