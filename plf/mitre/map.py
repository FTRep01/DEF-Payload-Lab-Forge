MAPPING = {
    "discovery": {"technique": "T1082", "name": "System Information Discovery"},
    "staging": {"technique": "T1074", "name": "Data Staged"},
    "execution": {"technique": "T1059", "name": "Command and Scripting Interpreter"},
}

def map_events(events: list[dict]) -> list[dict]:
    out = []
    seen = set()
    for event in events:
        item = MAPPING.get(event["family"])
        if item and item["technique"] not in seen:
            out.append(item | {"simulated": True})
            seen.add(item["technique"])
    return out
