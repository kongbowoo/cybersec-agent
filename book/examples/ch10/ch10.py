import json

def parse_response(status: int, body: bytes, limit: int = 4096) -> dict:
    if type(status) is not int or status != 200:
        raise ValueError("unexpected status")
    if not isinstance(body, bytes):
        raise TypeError("body must be bytes")
    if type(limit) is not int or limit <= 0 or len(body) > limit:
        raise ValueError("body limit")
    try:
        data = json.loads(body)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError("invalid JSON response") from exc
    if not isinstance(data, dict) or type(data.get("pps")) is not int:
        raise ValueError("invalid schema")
    if data["pps"] < 0:
        raise ValueError("negative PPS")
    return data

if __name__ == "__main__":
    print(parse_response(200, b'{"pps": 1200}'))
