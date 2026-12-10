import json
import os

def validate(raw: str, allowed_ids: set[str]) -> dict:
    if not isinstance(raw, str):
        raise TypeError("raw response must be a string")
    if not isinstance(allowed_ids, set) or any(not isinstance(item, str) for item in allowed_ids):
        raise TypeError("allowed_ids must be a set of strings")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("response is not valid JSON") from exc
    if not isinstance(data, dict) or set(data) != {"status", "evidence_ids"}:
        raise ValueError("invalid fields")
    if not isinstance(data["status"], str) or data["status"] not in ("review", "unknown"):
        raise ValueError("invalid status")
    ids = data["evidence_ids"]
    if not isinstance(ids, list) or any(not isinstance(item, str) or item not in allowed_ids for item in ids):
        raise ValueError("invalid evidence")
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate evidence IDs")
    if data["status"] == "review" and not ids:
        raise ValueError("missing evidence")
    return data

def live() -> dict:
    """Optional live call; requires a compatible OpenAI SDK, model and API key."""
    from openai import OpenAI
    model = os.environ.get("OPENAI_MODEL")
    if not model:
        raise RuntimeError("OPENAI_MODEL is not configured")
    client = OpenAI(timeout=20, max_retries=0)
    response = client.responses.create(
        model=model,
        input="Evidence e1: simulated PPS 1200, baseline 100. Recommend review or unknown.",
        text={"format": {
            "type": "json_schema",
            "name": "report",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "status": {"type": "string", "enum": ["review", "unknown"]},
                    "evidence_ids": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["status", "evidence_ids"],
                "additionalProperties": False,
            },
        }},
        max_output_tokens=300,
    )
    for item in response.output:
        if getattr(item, "type", None) == "message":
            for part in getattr(item, "content", []):
                if getattr(part, "type", None) == "refusal":
                    raise PermissionError("model refused the request")
    if response.status != "completed" or not response.output_text:
        raise RuntimeError(f"model response did not complete successfully: {response.status}")
    return validate(response.output_text, {"e1"})

if __name__ == "__main__":
    print(validate('{"status":"review","evidence_ids":["e1"]}', {"e1"}))
