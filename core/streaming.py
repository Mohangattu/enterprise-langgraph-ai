

from typing import Iterator


def stream_graph(graph, state, thread_id: str) -> Iterator:
    

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    yield from graph.stream(
        state,
        config=config,
        stream_mode="updates"
    )