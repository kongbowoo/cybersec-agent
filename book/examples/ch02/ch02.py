def route(intent: str, pps: int = 0) -> dict:
    if not isinstance(intent, str):
        raise TypeError("intent must be a string")
    if intent == "explain":
        return {"mode": "answer", "text": "PPS means packets per second"}
    if intent == "inspect":
        if type(pps) is not int:
            raise TypeError("pps must be an integer")
        if pps < 0:
            raise ValueError("negative PPS")
        return {"mode": "tool", "evidence": {"pps": pps, "source": "simulated"}}
    return {"mode": "clarify"}

if __name__ == "__main__":
    print(route("inspect", 1200))
