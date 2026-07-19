
from config import llm
from core.retry import retry
from .models import ResearchDecision
from .prompt import (
    RESEARCH_SUPERVISOR_PROMPT,
    RESEARCH_AGENT_DESCRIPTIONS,
    WEB_AGENT_PROMPT,
    DOCUMENTATION_AGENT_PROMPT,
)
from .state import ResearchState


supervisor_llm = llm.with_structured_output(ResearchDecision)
@retry
def supervisor_agent(state: ResearchState):

    prompt = RESEARCH_SUPERVISOR_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
        iterations=state["iterations"],
        agent_descriptions=RESEARCH_AGENT_DESCRIPTIONS,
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
def web_agent(state: ResearchState):

    prompt = WEB_AGENT_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
    )

    response = llm.invoke(prompt)

    return {
        "current_draft": response.content,
        "messages": [response],
    }


@retry
def documentation_agent(state: ResearchState):

    prompt = DOCUMENTATION_AGENT_PROMPT.format(
        query=state["query"],
        draft=state["current_draft"],
    )

    response = llm.invoke(prompt)

    return {
        "current_draft": response.content,
        "messages": [response],
    }