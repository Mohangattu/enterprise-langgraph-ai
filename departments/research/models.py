from typing import Literal
from pydantic import BaseModel, Field
class ResearchDecision(BaseModel):
    """
    Decision made by the Research Supervisor.
    """

    next_agent: Literal[
        "web",
        "documentation",
        "finish"
    ] = Field(
        description="The next worker that should execute."
    )

    reason: str = Field(
        description="Reason for selecting the next worker."
    )


class ResearchResult(BaseModel):
    """
    Final output produced by the Research Department.
    """

    content: str = Field(
        description="Final research response."
    )

    summary: str = Field(
        description="Short summary of the research."
    )