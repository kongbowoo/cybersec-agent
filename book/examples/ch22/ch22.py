def normalize(data: dict) -> dict:
    pps = data["pps"]
    if type(pps) is not int or pps < 0:
        raise ValueError("invalid PPS")
    return {"pps":pps}

def classify(data: dict) -> str:
    return "review" if data["pps"] >= 1000 else "no_threshold_hit"

def build():
    from langchain_core.runnables import RunnableLambda
    return RunnableLambda(normalize) | RunnableLambda(classify)

if __name__ == "__main__":
    print(build().invoke({"pps":1200}))
