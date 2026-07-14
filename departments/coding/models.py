from typing import Literal

from pydantic import BaseModel, Field


CodingAgent = Literal[
    "python",
    "java",
    "finish",
]


class CodingDecision(BaseModel):
    next_agent: CodingAgent = Field(
        description="The next coding agent to execute."
    )

    reason: str = Field(
        description="Reason for selecting the next coding agent."
    )


class CodingResult(BaseModel):
    content: str = Field(
        description="Final coding response."
    )

    summary: str = Field(
        description="Short summary of the coding task."
    )