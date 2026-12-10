def observe(names: list[str]) -> dict:
    normalized = [n.lower().rstrip(".") for n in names]
    if any(not n for n in normalized):
        raise ValueError("empty name")
    total = len(normalized)
    return {"total":total,"unique":len(set(normalized)),
            "ratio":len(set(normalized))/total if total else 0}

def plan(names: list[str]) -> list[str]:
    evidence = observe(names)
    if not evidence["total"]:
        return ["collect_more"]
    if evidence["total"] >= 4 and evidence["ratio"] >= .75:
        return ["compare_baseline","manual_review"]
    return ["record_evidence"]

if __name__ == "__main__":
    print(plan(["a.example","b.example","c.example","d.example"]))
