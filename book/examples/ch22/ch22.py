def normalize(data: dict) -> dict:
    if not isinstance(data, dict) or "pps" not in data:
        raise ValueError("PPS required")
    pps = data["pps"]
    if type(pps) is not int or pps < 0:
        raise ValueError("invalid PPS")
    return {"pps": pps}

def classify(data: dict) -> str:
    return "review" if normalize(data)["pps"] >= 1000 else "no_threshold_hit"

def build():
    from langchain_core.runnables import RunnableLambda
    return RunnableLambda(normalize) | RunnableLambda(classify)

if __name__ == "__main__":
    chain = build()
    print(chain.invoke({"pps": 1200}))
    print(chain.batch([{"pps": 1200}, {"pps": 999}]))
