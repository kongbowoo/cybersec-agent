"""Integrated offline CyberSec Knowledge Agent lab for chapters 26-30."""
from pathlib import Path
import importlib.util
import sqlite3

EXAMPLES = Path(__file__).resolve().parents[1]

def load_chapter_module(name: str, chapter: int):
    module_path = EXAMPLES / f"ch{chapter}" / f"ch{chapter}.py"
    spec = importlib.util.spec_from_file_location(name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load chapter module: {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ch26 = load_chapter_module("chapter26", 26)
ch27 = load_chapter_module("chapter27", 27)
ch29 = load_chapter_module("chapter29", 29)
ch30 = load_chapter_module("chapter30", 30)
embed = ch26.embed
initialize, add, search = ch27.initialize, ch27.add, ch27.search
hybrid_search = ch29.hybrid_search
init_memory, remember, recall = ch30.initialize, ch30.remember, ch30.recall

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
            if query.strip():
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
