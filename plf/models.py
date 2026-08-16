from dataclasses import dataclass, field
from typing import Any
import hashlib
import json
import time

@dataclass
class Event:
    id: str
    case_id: str
    timestamp: float
    kind: str
    family: str
    source: str
    data: dict[str, Any] = field(default_factory=dict)
    tags: list[str] = field(default_factory=list)

    def fingerprint(self) -> str:
        raw = json.dumps({
            "case_id": self.case_id, "kind": self.kind, "family": self.family,
            "source": self.source, "data": self.data, "tags": self.tags
        }, sort_keys=True).encode()
        return hashlib.sha256(raw).hexdigest()
