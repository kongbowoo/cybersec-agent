import json

def parse_response(status: int, body: bytes, limit: int = 4096) -> dict:
    if status != 200:
        raise ValueError("unexpected status")
    if limit <= 0 or len(body) > limit:
        raise ValueError("body limit")
    data = json.loads(body)
    if not isinstance(data,dict) or type(data.get("pps")) is not int:
        raise ValueError("invalid schema")
    if data["pps"] < 0:
        raise ValueError("negative PPS")
    return data

if __name__ == "__main__":
    print(parse_response(200,b'{"pps":1200}'))
