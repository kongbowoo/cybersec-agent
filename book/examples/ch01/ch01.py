from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Observation:
    pps: int
    baseline: int
    source: str = "simulated"

@dataclass(frozen=True)
class Report:
    status: str
    evidence: tuple[Observation, ...]

def analyze(samples: Iterable[Observation], max_steps: int = 3) -> Report:
    if type(max_steps) is not int or max_steps <= 0:
        raise ValueError("max_steps must be a positive integer")
    evidence: list[Observation] = []
    for sample in samples:
        if not isinstance(sample, Observation):
            raise TypeError("samples must contain Observation values")
        if type(sample.pps) is not int or type(sample.baseline) is not int:
            raise TypeError("pps and baseline must be integers")
        if sample.pps < 0 or sample.baseline <= 0:
            raise ValueError("invalid observation")
        evidence.append(sample)
        if sample.pps / sample.baseline >= 10:
            return Report("review", tuple(evidence))
        if len(evidence) >= max_steps:
            return Report("budget_exhausted", tuple(evidence))
    return Report("no_threshold_hit" if evidence else "no_data", tuple(evidence))

if __name__ == "__main__":
    print(analyze([Observation(100, 100), Observation(1200, 100)]))
