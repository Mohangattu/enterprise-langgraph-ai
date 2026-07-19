

from langgraph.graph import StateGraph, START, END

from .state import ResearchState
from .agents import (
    supervisor_agent,
    web_agent,
    documentation_agent,
)
from core.checkpoint import checkpointer

def route(state: ResearchState):

    return state["next_agent"]


builder = StateGraph(ResearchState)

builder.add_node("supervisor", supervisor_agent)
builder.add_node("web", web_agent)
builder.add_node("documentation", documentation_agent)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "web": "web",
        "documentation": "documentation",
        "finish": END,
    },
)

builder.add_edge("web", "supervisor")
builder.add_edge("documentation", "supervisor")

research_graph = builder.compile(checkpointer=checkpointer)