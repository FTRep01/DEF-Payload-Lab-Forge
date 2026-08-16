from plf.models import Event

def normalize(events: list[Event]) -> list[dict]:
    return [{
        "event_id": e.id,
        "case_id": e.case_id,
        "timestamp": e.timestamp,
        "category": e.kind,
        "family": e.family,
        "source": e.source,
        "tags": sorted(set(e.tags)),
        "data": e.data,
        "fingerprint": e.fingerprint(),
    } for e in events]
