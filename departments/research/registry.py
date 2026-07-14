
from dataclasses import dataclass
from typing import Callable

from .agents import (
    web_agent,
    documentation_agent,
)


@dataclass(frozen=True)
class AgentCard:
    """
    Metadata about a research agent.
    """
    name: str
    description: str
    handler: Callable


RESEARCH_AGENTS = {
    "web": AgentCard(
        name="web",
        description="Researches technical concepts, technologies, and comparisons.",
        handler=web_agent,
    ),
    "documentation": AgentCard(
        name="documentation",
        description="Organizes and polishes research into professional documentation.",
        handler=documentation_agent,
    ),
}


def get_agent(name: str) -> Callable:
    """
    Return the handler for a research agent.
    """
    return RESEARCH_AGENTS[name].handler


def get_agent_descriptions() -> str:
    """
    Returns a formatted description of all research agents.
    This is injected into the supervisor prompt.
    """
    return "\n".join(
        f"- {agent.name}: {agent.description}"
        for agent in RESEARCH_AGENTS.values()
    )


def list_agents() -> list[str]:
    """
    Returns the names of all registered agents.
    """
    return list(RESEARCH_AGENTS.keys())