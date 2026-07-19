from graphs.ceo_graph import ceo_graph
from core.streaming import stream_graph
from core.exceptions import (
    ConfigurationError,
    GraphExecutionError,
    DepartmentExecutionError,
    LLMError,
    ValidationError,
)
from core.logger import logger


def main():

    print("=" * 60)
    print("Enterprise Hierarchical Multi-Agent AI Assistant")
    print("=" * 60)

    while True:

        query = input("\nUser: ").strip()

        if query.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            break

        # Validate input
        if not query:
            print("Please enter a query.")
            continue

        initial_state = {
            "user_query": query,
            "next_department": "",
            "department_outputs": {},
            "iterations": 0,
            "final_response": "",
        }

        try:
            for chunk in stream_graph(ceo_graph, initial_state, "user_123"):
                # chunk is a dict: { node_name: state_updates }
                for node_name, updates in chunk.items():

                    # Show progress for intermediate nodes
                    if node_name in ("supervisor", "research", "coding"):
                        next_step = updates.get("next_department", "")
                        iteration = updates.get("iterations", "")
                        if next_step:
                            print(
                                f"\n[{node_name}] → routing to: {next_step}"
                                f"  (iteration {iteration})"
                            )
                        else:
                            print(f"\n[{node_name}] completed.")

                    # Print the final answer when the supervisor produces it
                    final = updates.get("final_response", "")
                    if final:
                        print("\nAssistant:\n")
                        print(final)

        except ValidationError as e:
            logger.warning("Validation error: %s", e)
            print(f"\nInvalid input: {e}")

        except LLMError as e:
            logger.error("LLM error: %s", e)
            print(f"\nThe AI model failed to respond. Please try again. ({e})")

        except DepartmentExecutionError as e:
            logger.error("Department error: %s", e)
            print(f"\nA department failed during execution. ({e})")

        except GraphExecutionError as e:
            logger.error("Graph error: %s", e)
            print(f"\nThe agent graph encountered an error. ({e})")

        except ConfigurationError as e:
            logger.critical("Configuration error: %s", e)
            print(f"\nConfiguration error — check your .env file. ({e})")
            break


if __name__ == "__main__":
    main()