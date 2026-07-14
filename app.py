from graphs.ceo_graph import ceo_graph


def main():

    print("=" * 60)
    print("Enterprise Hierarchical Multi-Agent AI Assistant")
    print("=" * 60)

    while True:

        query = input("\nUser: ").strip()

        if query.lower() in {"exit", "quit"}:
            print("\nGoodbye!")
            break

        initial_state = {
            "user_query": query,
            "next_department": "",
            "department_outputs": {},
            "iterations": 0,
            "final_response": "",
        }

        result = ceo_graph.invoke(initial_state)

        print("\nAssistant:\n")
        print(result["final_response"])


if __name__ == "__main__":
    main()