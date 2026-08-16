import hashlib
import json
from pathlib import Path

def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def write_manifest(directory: str | Path) -> dict:
    directory = Path(directory)
    manifest = {}
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and p.name != "manifest.json"):
        manifest[str(path.relative_to(directory))] = sha256_file(path)
    result = {"algorithm": "SHA-256", "files": manifest}
    (directory / "manifest.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result
