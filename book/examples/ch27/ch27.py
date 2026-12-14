"""SQLite-backed exact vector search demo with tenant and protocol filtering."""
import json
import math
import sqlite3

def cosine(a: list[float], b: list[float]) -> float:
    if not isinstance(a, list) or not isinstance(b, list) or not a or len(a) != len(b):
        raise ValueError("vectors must be non-empty lists with equal dimensions")
    if any(type(x) not in (int, float) or not math.isfinite(x) for x in a + b):
        raise ValueError("vector elements must be finite numbers")
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    return sum(x*y for x, y in zip(a, b)) / (na*nb) if na and nb else 0.0

def initialize(db: sqlite3.Connection) -> None:
    db.execute("""CREATE TABLE IF NOT EXISTS docs(
        tenant TEXT NOT NULL, id TEXT NOT NULL, protocol TEXT NOT NULL,
        vector TEXT NOT NULL, source TEXT NOT NULL,
        PRIMARY KEY(tenant,id))""")

def add(db: sqlite3.Connection, tenant: str, doc_id: str, protocol: str,
        vector: list[float], source: str) -> None:
    if not all(isinstance(x, str) and x for x in (tenant, doc_id, protocol, source)):
        raise ValueError("metadata fields must be non-empty strings")
    if not isinstance(vector, list) or not vector:
        raise ValueError("vector must be a non-empty list")
    if any(type(x) not in (int, float) or not math.isfinite(x) for x in vector):
        raise ValueError("invalid vector")
    db.execute("INSERT OR REPLACE INTO docs VALUES(?,?,?,?,?)",
               (tenant, doc_id, protocol, json.dumps(vector), source))

def search(db: sqlite3.Connection, tenant: str, protocol: str,
           query: list[float], k: int = 3) -> list[dict]:
    if type(k) is not int or k <= 0:
        raise ValueError("k must be a positive integer")
    rows = db.execute(
        "SELECT id,vector,source FROM docs WHERE tenant=? AND protocol=?",
        (tenant, protocol)).fetchall()
    scored = []
    for doc_id, raw_vector, source in rows:
        scored.append({"id": doc_id, "score": cosine(query, json.loads(raw_vector)),
                       "source": source})
    return sorted(scored, key=lambda row: (-row["score"], row["id"]))[:k]

if __name__ == "__main__":
    with sqlite3.connect(":memory:") as db:
        initialize(db)
        add(db, "team-a", "dns-1", "DNS", [1.0, 0.0], "rfc-example")
        add(db, "team-b", "dns-secret", "DNS", [1.0, 0.0], "private")
        print(search(db, "team-a", "DNS", [1.0, 0.0]))
