from langgraph.graph import StateGraph, START, END

from .state import CodingState
from .agents import (
    supervisor_agent,
    python_agent,
    java_agent,
)
from core.checkpoint import checkpointer

def route(state: CodingState):
    return state["next_agent"]


def build_coding_graph():

    builder = StateGraph(CodingState)

    builder.add_node("supervisor", supervisor_agent)
    builder.add_node("python", python_agent)
    builder.add_node("java", java_agent)

    builder.add_edge(START, "supervisor")

    builder.add_conditional_edges(
        "supervisor",
        route,
        {
            "python": "python",
            "java": "java",
            "finish": END,
        },
    )

    builder.add_edge("python", "supervisor")
    builder.add_edge("java", "supervisor")

    return builder.compile(checkpointer=checkpointer)


coding_graph = build_coding_graph()