from pathlib import Path
from plf.integrity.manifest import write_manifest

def test_manifest(tmp_path: Path):
    (tmp_path / "evidence.txt").write_text("hello", encoding="utf-8")
    result = write_manifest(tmp_path)
    assert result["algorithm"] == "SHA-256"
    assert "evidence.txt" in result["files"]
    assert len(result["files"]["evidence.txt"]) == 64
