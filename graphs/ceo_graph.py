from langgraph.graph import (
    StateGraph,
    START,
    END,
)
from core.checkpoint import checkpointer
from core.exceptions import GraphExecutionError
from core.logger import logger
from state import CEOState

from agents import (
    ceo_supervisor,
    research_department,
    coding_department,
)


# ---------------------------------------------------------
# Router
# ---------------------------------------------------------

def route_department(state: CEOState):

    return state["next_department"]


# ---------------------------------------------------------
# Graph Builder
# ---------------------------------------------------------

def build_ceo_graph():

    try:
        builder = StateGraph(CEOState)

        # CEO Supervisor
        builder.add_node(
            "supervisor",
            ceo_supervisor,
        )

        # Department Nodes
        builder.add_node(
            "research",
            research_department,
        )

        builder.add_node(
            "coding",
            coding_department,
        )

        # Start
        builder.add_edge(
            START,
            "supervisor",
        )

        # Supervisor Routing
        builder.add_conditional_edges(
            "supervisor",
            route_department,
            {
                "research": "research",
                "coding": "coding",
                "finish": END,
            },
        )

        # Departments always return to CEO
        builder.add_edge(
            "research",
            "supervisor",
        )

        builder.add_edge(
            "coding",
            "supervisor",
        )

        return builder.compile(checkpointer=checkpointer)

    except Exception as e:
        logger.error("Failed to build CEO graph: %s", e)
        raise GraphExecutionError(
            "CEO graph construction failed."
        ) from e


ceo_graph = build_ceo_graph()