from pathlib import Path
import yaml
from plf.generators.safe import generate_payload
from plf.models import Event

def load_case(path: str | Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)

def compile_case(case: dict) -> list[Event]:
    events = []
    base = 1700000000.0
    for idx, step in enumerate(case.get("steps", [])):
        payload = generate_payload(
            step["generator"],
            int(case.get("seed", 0)) + idx,
            step.get("params", {}),
        )
        events.append(Event(
            id=f"{case['id']}-{idx+1:03d}",
            case_id=case["id"],
            timestamp=base + idx,
            kind="synthetic_payload",
            family=step.get("family", payload.family),
            source="plf",
            data={
                "step": step["id"],
                "generator": step["generator"],
                "content": payload.content,
                "metadata": payload.metadata,
                "iocs": payload.iocs,
            },
            tags=["synthetic", "safe", step.get("family", payload.family)],
        ))
    return events
