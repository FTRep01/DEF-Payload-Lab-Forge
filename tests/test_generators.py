from plf.generators.safe import generate_payload

def test_generator_is_deterministic():
    a = generate_payload("process_marker", 42, {"action": "x"})
    b = generate_payload("process_marker", 42, {"action": "x"})
    assert a.content == b.content

def test_encoded_marker_is_inert():
    p = generate_payload("encoded_marker", 1, {"value": "ABC"})
    assert p.metadata["safe"] is True
    assert "LAB::" not in p.content
