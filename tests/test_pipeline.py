from plf.scenarios.compiler import load_case, compile_case
from plf.telemetry.normalize import normalize
from plf.detection.rules import detect
from plf.correlation.graph import correlate
from plf.risk.scoring import score
from plf.mitre.map import map_events

def test_chain_pipeline():
    case = load_case("cases/chain-demo.yaml")
    events = normalize(compile_case(case))
    findings = detect(events)
    correlations = correlate(events, findings)
    risk = score(events, findings, correlations)
    mitre = map_events(events)

    assert len(events) == 5
    assert len(findings) >= 3
    assert correlations
    assert risk["score"] > 0
    assert any(x["technique"] == "T1082" for x in mitre)
