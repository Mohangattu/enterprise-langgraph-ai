from typing import Literal

from pydantic import BaseModel, Field
Department = Literal[
    "research",
    "coding",
    "finish",
]
class CEODecision(BaseModel):
    """
    Decision made by the CEO Supervisor.
    """

    next_department: Department = Field(
        description="The next department that should execute."
    )

    reason: str = Field(
        description="Reason for selecting the department."
    )


class CEOResult(BaseModel):
    """
    Final response returned to the user.
    """

    response: str = Field(
        description="Final combined response."
    )