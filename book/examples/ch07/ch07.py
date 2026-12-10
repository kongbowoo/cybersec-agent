from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class Sample:
    pps: int
    baseline: int

class Reader(Protocol):
    def read(self) -> Sample: ...

class DemoReader:
    def read(self) -> Sample:
        return Sample(1200, 100)

class Analyzer:
    def __init__(self, reader: Reader) -> None:
        self.reader = reader

    def ratio(self) -> float:
        sample = self.reader.read()
        if not isinstance(sample, Sample):
            raise TypeError("reader must return Sample")
        if type(sample.pps) is not int or type(sample.baseline) is not int:
            raise TypeError("pps and baseline must be integers")
        if sample.baseline <= 0 or sample.pps < 0:
            raise ValueError("invalid sample")
        return sample.pps / sample.baseline

if __name__ == "__main__":
    print(Analyzer(DemoReader()).ratio())
