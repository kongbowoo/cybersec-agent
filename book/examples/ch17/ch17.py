def react(read, baseline, threshold: float = 10) -> dict:
    first = read()
    if first < 0:
        raise ValueError("invalid PPS")
    history = [{"action":"read","pps":first}]
    if first == 0:
        return {"status":"no_traffic","history":history}
    ref = baseline()
    if ref <= 0:
        return {"status":"unknown","history":history}
    history.append({"action":"baseline","pps":ref})
    return {"status":"review" if first/ref >= threshold else "no_threshold_hit",
            "history":history}

if __name__ == "__main__":
    print(react(lambda:1200,lambda:100))
