from dataclasses import dataclass
from typing import Callable

from .agents import (
    python_agent,
    java_agent,
)


@dataclass(frozen=True)
class AgentCard:
    name: str
    description: str
    handler: Callable


CODING_AGENTS = {
    "python": AgentCard(
        name="python",
        description="Generates, debugs, and explains Python code.",
        handler=python_agent,
    ),
    "java": AgentCard(
        name="java",
        description="Generates, debugs, and explains Java code.",
        handler=java_agent,
    ),
}


def get_agent(name: str) -> Callable:
    return CODING_AGENTS[name].handler


def get_agent_descriptions() -> str:
    return "\n".join(
        f"- {agent.name}: {agent.description}"
        for agent in CODING_AGENTS.values()
    )


def list_agents():
    return list(CODING_AGENTS.keys())