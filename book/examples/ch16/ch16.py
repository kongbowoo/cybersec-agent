from collections.abc import Callable

def run(decide: Callable[[list[dict]], str], read: Callable[[], dict],
        max_steps: int = 3) -> dict:
    if max_steps <= 0:
        raise ValueError("invalid budget")
    evidence = []
    for _ in range(max_steps):
        action = decide(list(evidence))
        if action == "finish":
            return {"status":"finished","evidence":evidence}
        if action != "read":
            raise ValueError("unknown action")
        evidence.append(read())
    return {"status":"budget_exhausted","evidence":evidence}

if __name__ == "__main__":
    print(run(lambda e: "finish" if e else "read",
              lambda: {"pps":1200,"source":"simulated"}))
