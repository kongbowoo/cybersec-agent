from typing import TypedDict

class State(TypedDict):
    pps: int
    status: str

def route(state: State) -> str:
    pps = state.get("pps")
    if type(pps) is not int or pps < 0:
        raise ValueError("invalid PPS")
    return "review" if pps >= 1000 else "record"

def build():
    from langgraph.graph import StateGraph, START, END
    from langgraph.checkpoint.memory import InMemorySaver
    graph = StateGraph(State)
    graph.add_node("review", lambda s: {"status": "review"})
    graph.add_node("record", lambda s: {"status": "no_threshold_hit"})
    graph.add_conditional_edges(START, route, {"review": "review", "record": "record"})
    graph.add_edge("review", END)
    graph.add_edge("record", END)
    return graph.compile(checkpointer=InMemorySaver())

if __name__ == "__main__":
    app = build()
    config = {"configurable": {"thread_id": "demo-1"}}
    print(app.invoke({"pps": 1200, "status": ""}, config))
    print(app.get_state(config).values)
