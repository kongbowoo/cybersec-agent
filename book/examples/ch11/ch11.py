import math
from numbers import Real

def probabilities(logits: list[float], temperature: float = 1) -> list[float]:
    """Return a numerically stable softmax distribution."""
    if not isinstance(logits, list) or not logits:
        raise ValueError("logits must be a non-empty list")
    if isinstance(temperature, bool) or not isinstance(temperature, Real):
        raise TypeError("temperature must be a real number")
    if not math.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and positive")
    if any(isinstance(x, bool) or not isinstance(x, Real) for x in logits):
        raise TypeError("logits must contain real numbers")
    if not all(math.isfinite(x) for x in logits):
        raise ValueError("logits must be finite")
    peak = max(logits)
    weights = [math.exp((x - peak) / temperature) for x in logits]
    total = math.fsum(weights)
    return [weight / total for weight in weights]

if __name__ == "__main__":
    print(probabilities([3, 2, 1], 0.5))
