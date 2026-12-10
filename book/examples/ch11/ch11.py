import math

def probabilities(logits: list[float], temperature: float = 1) -> list[float]:
    if not logits or not math.isfinite(temperature) or temperature <= 0:
        raise ValueError("invalid input")
    if not all(math.isfinite(x) for x in logits):
        raise ValueError("nonfinite logits")
    peak = max(logits)
    weights = [math.exp((x-peak)/temperature) for x in logits]
    total = sum(weights)
    return [w/total for w in weights]

if __name__ == "__main__":
    print(probabilities([3,2,1],.5))
