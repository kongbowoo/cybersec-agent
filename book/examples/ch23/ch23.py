from typing import TypedDict

class State(TypedDict):
    pps: int
    status: str

def route(state: State) -> str:
    if state["pps"] < 0:
        raise ValueError("invalid PPS")
    return "review" if state["pps"] >= 1000 else "record"

def build():
    from langgraph.graph import StateGraph, START, END
    graph = StateGraph(State)
    graph.add_node("review",lambda s: {"status":"review"})
    graph.add_node("record",lambda s: {"status":"no_threshold_hit"})
    graph.add_conditional_edges(START,route,{"review":"review","record":"record"})
    graph.add_edge("review",END)
    graph.add_edge("record",END)
    return graph.compile()

if __name__ == "__main__":
    print(build().invoke({"pps":1200,"status":""}))
