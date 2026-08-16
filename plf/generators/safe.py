"""Safe synthetic payload generators.

The generators deliberately return inert markers. They never invoke a shell,
interpreter, network client, downloader, persistence mechanism, or exploit.
"""
import base64
import hashlib
import json
import random
from dataclasses import dataclass

@dataclass
class SafePayload:
    family: str
    name: str
    content: str
    iocs: list[dict]
    metadata: dict

def _token(seed: int, label: str) -> str:
    return hashlib.sha256(f"{seed}:{label}".encode()).hexdigest()[:20]

def process_marker(seed: int, action: str) -> SafePayload:
    token = _token(seed, action)
    marker = f"PLF::PROCESS::{action}::LAB::{token}"
    return SafePayload(
        family="process",
        name="process_marker",
        content=marker,
        iocs=[{"type": "lab-token", "value": token}],
        metadata={"action": action, "safe": True},
    )

def encoded_marker(seed: int, value: str) -> SafePayload:
    raw = f"PLF::ENCODED::{value}::{_token(seed, value)}".encode()
    encoded = base64.b64encode(raw).decode()
    return SafePayload(
        family="encoding",
        name="encoded_marker",
        content=encoded,
        iocs=[{"type": "encoded-lab-token", "value": encoded}],
        metadata={"encoding": "base64", "safe": True},
    )

def generate_payload(generator: str, seed: int, params: dict) -> SafePayload:
    if generator == "process_marker":
        return process_marker(seed, params.get("action", "unknown"))
    if generator == "encoded_marker":
        return encoded_marker(seed, params.get("value", "LAB_VALUE"))
    raise ValueError(f"Unknown safe generator: {generator}")
