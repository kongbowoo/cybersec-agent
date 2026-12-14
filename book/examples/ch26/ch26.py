"""Transparent bag-of-words embedding demo; not a semantic model."""
import math
import re
from collections import Counter

TOKEN = re.compile(r"[a-z0-9]+|[\\u4e00-\\u9fff]", re.IGNORECASE)

def tokenize(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return [token.lower() for token in TOKEN.findall(text)]

def embed(text: str) -> Counter[str]:
    return Counter(tokenize(text))

def cosine(a: Counter[str], b: Counter[str]) -> float:
    if not isinstance(a, Counter) or not isinstance(b, Counter):
        raise TypeError("vectors must be Counter instances")
    keys = a.keys() | b.keys()
    dot = sum(a[k] * b[k] for k in keys)
    norm_a = math.sqrt(sum(v * v for v in a.values()))
    norm_b = math.sqrt(sum(v * v for v in b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0

def rank(query: str, documents: dict[str, str]) -> list[tuple[str, float]]:
    query_vector = embed(query)
    return sorted(((doc_id, cosine(query_vector, embed(text)))
                   for doc_id, text in documents.items()),
                  key=lambda item: (-item[1], item[0]))

if __name__ == "__main__":
    docs = {"dns": "DNS random subdomain detection",
            "http": "HTTP stream reset attack"}
    print(rank("DNS random subdomain", docs))
