import json
import os

def validate(raw: str, allowed_ids: set[str]) -> dict:
    data = json.loads(raw)
    if not isinstance(data,dict) or set(data) != {"status","evidence_ids"}:
        raise ValueError("invalid fields")
    if data["status"] not in ("review","unknown"):
        raise ValueError("invalid status")
    ids = data["evidence_ids"]
    if not isinstance(ids,list) or any(not isinstance(i,str) or i not in allowed_ids for i in ids):
        raise ValueError("invalid evidence")
    if data["status"] == "review" and not ids:
        raise ValueError("missing evidence")
    return data

def live() -> dict:
    from openai import OpenAI
    client = OpenAI(timeout=20,max_retries=0)
    response = client.responses.create(
        model=os.environ["OPENAI_MODEL"],
        input="Evidence e1: simulated PPS 1200, baseline 100. Recommend review or unknown.",
        text={"format":{"type":"json_schema","name":"report","strict":True,
          "schema":{"type":"object","properties":{
            "status":{"type":"string","enum":["review","unknown"]},
            "evidence_ids":{"type":"array","items":{"type":"string"}}},
            "required":["status","evidence_ids"],"additionalProperties":False}}},
        max_output_tokens=300)
    if response.status != "completed" or not response.output_text:
        raise ValueError("incomplete or refused response")
    return validate(response.output_text,{"e1"})

if __name__ == "__main__":
    print(validate('{"status":"review","evidence_ids":["e1"]}',{"e1"}))
