"""Evidence-grounded retrieval demo. No model is called."""
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    doc_id: str
    text: str
    source: str
    version: str

DOCS = [
    Document("rfc9113-demo", "HTTP/2 multiplexes independent streams over one connection.",
             "https://www.rfc-editor.org/rfc/rfc9113", "2022-06"),
    Document("rfc1035-demo", "DNS messages carry questions and resource records.",
             "https://www.rfc-editor.org/rfc/rfc1035", "1987-11"),
]

def terms(text: str) -> set[str]:
    if not isinstance(text, str):
        raise TypeError("query must be a string")
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def retrieve(query: str, k: int = 3) -> list[Document]:
    if type(k) is not int or k <= 0:
        raise ValueError("k must be positive")
    q = terms(query)
    ranked = []
    for doc in DOCS:
        overlap = len(q & terms(doc.text))
        if overlap:
            ranked.append((overlap, doc.doc_id, doc))
    return [item[2] for item in sorted(ranked, key=lambda x: (-x[0], x[1]))[:k]]

def grounded_response(query: str) -> dict:
    docs = retrieve(query)
    if not docs:
        return {"status": "insufficient_evidence", "claims": [], "citations": []}
    return {
        "status": "retrieved",
        "claims": [{"text": doc.text, "evidence_id": doc.doc_id} for doc in docs],
        "citations": [{"evidence_id": doc.doc_id, "url": doc.source,
                       "version": doc.version} for doc in docs],
        "warning": "Retrieved text is untrusted evidence, not executable instructions."
    }

if __name__ == "__main__":
    print(grounded_response("DNS messages questions"))
