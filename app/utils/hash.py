import hashlib
import json

def generate_request_hash(payload: dict) -> str:
    encoded = json.dumps(payload,sort_keys=True).encode()

    return hashlib.sha256(encoded).hexdigest()

