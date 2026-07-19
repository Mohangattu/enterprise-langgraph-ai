from graphs.ceo_graph import ceo_graph

from core.logger import logger
from core.exceptions import (
    GraphExecutionError,
)


class ChatService:

    @staticmethod
    def chat(
        query: str,
        thread_id: str,
    ):

        state = {
            "user_query": query,
            "next_department": "",
            "department_outputs": {},
            "iterations": 0,
            "final_response": "",
        }

        try:

            logger.info(
                "Thread %s started",
                thread_id,
            )

            result = ceo_graph.invoke(
                state,
                config={
                    "configurable": {
                        "thread_id": thread_id,
                    }
                },
            )

            logger.info(
                "Thread %s completed",
                thread_id,
            )

            return result

        except Exception as e:

            logger.exception(e)

            raise GraphExecutionError(
                "Graph execution failed."
            ) from e