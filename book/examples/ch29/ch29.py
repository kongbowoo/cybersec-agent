"""Hybrid rank fusion with deterministic tie-breaking."""
from collections import defaultdict
from collections.abc import Iterable

def rrf(rankings: Iterable[Iterable[str]], k: int = 60) -> list[tuple[str, float]]:
    if type(k) is not int or k <= 0:
        raise ValueError("k must be a positive integer")
    scores: dict[str, float] = defaultdict(float)
    for ranking in rankings:
        seen: set[str] = set()
        for rank, doc_id in enumerate(ranking, start=1):
            if not isinstance(doc_id, str) or not doc_id:
                raise ValueError("document IDs must be non-empty strings")
            if doc_id in seen:
                continue
            scores[doc_id] += 1.0 / (k + rank)
            seen.add(doc_id)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))

def hybrid_search(keyword_rank: list[str], semantic_rank: list[str], k: int = 60,
                  limit: int = 5) -> list[dict]:
    if type(limit) is not int or limit <= 0:
        raise ValueError("limit must be positive")
    fused = rrf([keyword_rank, semantic_rank], k)
    return [{"doc_id": doc_id, "rrf_score": score, "rank": index}
            for index, (doc_id, score) in enumerate(fused[:limit], start=1)]

if __name__ == "__main__":
    print(hybrid_search(["CVE-2026-0001", "rfc9113"],
                        ["rfc9113", "report-1"]))
