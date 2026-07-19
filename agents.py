from config import llm

from models import CEODecision
from prompts import CEO_SUPERVISOR_PROMPT
from registry import (
    get_department,
    get_department_descriptions,
)
from state import CEOState
from core.retry import retry
from core.exceptions import DepartmentExecutionError
from core.logger import logger

supervisor_llm = llm.with_structured_output(CEODecision)


# ---------------------------------------------------------
# CEO Supervisor
# ---------------------------------------------------------
@retry
def ceo_supervisor(state: CEOState):

    prompt = CEO_SUPERVISOR_PROMPT.format(
        query=state["user_query"],
        department_descriptions=get_department_descriptions(),
        department_outputs=state["department_outputs"],
        iterations=state["iterations"],
    )

    decision = supervisor_llm.invoke(prompt)

    updates = {
        "next_department": decision.next_department,
        "iterations": state["iterations"] + 1,
    }

    if decision.next_department == "finish":

        response = "\n\n".join(
            state["department_outputs"].values()
        )

        updates["final_response"] = response

    return updates


# ---------------------------------------------------------
# Generic Department Executor
# ---------------------------------------------------------

def execute_department(
    state: CEOState,
    department_name: str,
):

    try:
        graph = get_department(department_name)

        result = graph.invoke(
            {
                "query": state["user_query"],
                "messages": [],
                "current_draft": "",
                "next_agent": "",
                "iterations": 0,
                "final_output": "",
            }
        )

        outputs = dict(state["department_outputs"])
        outputs[department_name] = result["final_output"]

        return {
            "department_outputs": outputs
        }

    except DepartmentExecutionError:
        # Already wrapped — just re-raise
        raise

    except Exception as e:
        logger.error(
            "Department '%s' failed: %s",
            department_name,
            e,
        )
        raise DepartmentExecutionError(
            f"Department '{department_name}' failed."
        ) from e


# ---------------------------------------------------------
# Research Department
# ---------------------------------------------------------

def research_department(state: CEOState):

    return execute_department(
        state,
        "research",
    )


# ---------------------------------------------------------
# Coding Department
# ---------------------------------------------------------

def coding_department(state: CEOState):

    return execute_department(
        state,
        "coding",
    )