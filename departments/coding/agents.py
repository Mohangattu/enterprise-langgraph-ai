from config import llm
from core.retry import retry
from .models import CodingDecision
from .prompts import (
    CODING_SUPERVISOR_PROMPT,
    CODING_AGENT_DESCRIPTIONS,
    PYTHON_AGENT_PROMPT,
    JAVA_AGENT_PROMPT,
)
from .state import CodingState


supervisor_llm = llm.with_structured_output(CodingDecision)

@retry
def supervisor_agent(state: CodingState):

    prompt = CODING_SUPERVISOR_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
        iterations=state["iterations"],
        agent_descriptions=CODING_AGENT_DESCRIPTIONS,
    )

    decision = supervisor_llm.invoke(prompt)

    updates = {
        "next_agent": decision.next_agent,
        "iterations": state["iterations"] + 1,
    }

    if decision.next_agent == "finish":
        updates["final_output"] = state["current_draft"]

    return updates

@retry
def python_agent(state: CodingState):

    prompt = PYTHON_AGENT_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
    )

    response = llm.invoke(prompt)

    return {
        "current_draft": response.content,
        "messages": [response],
    }

@retry
def java_agent(state: CodingState):

    prompt = JAVA_AGENT_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
    )

    response = llm.invoke(prompt)

    return {
        "current_draft": response.content,
        "messages": [response],
    }