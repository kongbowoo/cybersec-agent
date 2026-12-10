def route(intent: str, pps: int = 0) -> dict:
    if intent == "explain":
        return {"mode":"answer","text":"PPS means packets per second"}
    if intent == "inspect":
        if pps < 0:
            raise ValueError("negative PPS")
        return {"mode":"tool","evidence":{"pps":pps,"source":"simulated"}}
    return {"mode":"clarify"}

if __name__ == "__main__":
    print(route("inspect",1200))
