"""Integrated offline CyberSec Knowledge Agent lab for chapters 26-30."""
from pathlib import Path
import sqlite3
import sys

EXAMPLES = Path(__file__).resolve().parents[1]
if str(EXAMPLES) not in sys.path:
    sys.path.insert(0, str(EXAMPLES))

from ch26 import embed, cosine
from ch27 import initialize, add, search
from ch29 import hybrid_search
from ch30 import initialize as init_memory, remember, recall

DOCS = [
    {"id": "dns-rsl", "protocol": "DNS",
     "text": "DNS random subdomain queries can increase authoritative lookup load.",
     "source": "internal://lab/dns-rsl"},
    {"id": "http2-reset", "protocol": "HTTP",
     "text": "HTTP2 rapid reset behavior can create excessive stream processing.",
     "source": "internal://lab/http2-reset"},
    {"id": "dns-baseline", "protocol": "DNS",
     "text": "DNS query rate baselines help identify traffic anomalies.",
     "source": "internal://lab/dns-baseline"},
]

def dense(text: str, vocabulary: list[str]) -> list[float]:
    counts = embed(text)
    return [float(counts.get(term, 0)) for term in vocabulary]

def run(query: str = "DNS random subdomain query load") -> dict:
    vocabulary = sorted(set().union(*(embed(doc["text"]).keys() for doc in DOCS),
                                    embed(query).keys()))
    with sqlite3.connect(":memory:") as db:
        initialize(db)
        for doc in DOCS:
            add(db, "lab-tenant", doc["id"], doc["protocol"],
                dense(doc["text"], vocabulary), doc["source"])
        query_vector = dense(query, vocabulary)
        semantic = search(db, "lab-tenant", "DNS", query_vector, k=3) if embed(query) else []
        query_terms = set(embed(query))
        keyword = sorted(
            (doc for doc in DOCS if doc["protocol"] == "DNS"),
            key=lambda doc: (-len(query_terms & set(embed(doc["text"]))), doc["id"]),
        )
        keyword_ids = [doc["id"] for doc in keyword
                       if query_terms & set(embed(doc["text"]))]
        semantic_ids = [row["id"] for row in semantic]
        fused = hybrid_search(keyword_ids, semantic_ids, limit=3)
        lookup = {doc["id"]: doc for doc in DOCS}
        evidence = [{"id": row["doc_id"], "text": lookup[row["doc_id"]]["text"],
                     "source": lookup[row["doc_id"]]["source"]}
                    for row in fused]
        with sqlite3.connect(":memory:") as memory_db:
            init_memory(memory_db)
            remember(memory_db, "lab-tenant", "last-query", query,
                     "user query", 100, 200)
            memory_snapshot = recall(memory_db, "lab-tenant", 150)
    return {
        "mode": "offline_simulation",
        "query": query,
        "keyword_candidates": keyword_ids,
        "semantic_candidates": semantic_ids,
        "fused_evidence": evidence,
        "memory": memory_snapshot,
        "notice": "Bag-of-words demo only; no model API or external network access."
    }

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
