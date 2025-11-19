import json
import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

def test_core_identity_loadable():
    path = BASE_DIR / "core" / "identity" / "core_identity.yaml"
    assert path.exists(), "core_identity.yaml is missing"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert "project" in data
    assert "owner" in data
    assert "namo_identity" in data

def test_semantic_vector_structure():
    path = BASE_DIR / "core" / "identity" / "semantic_vector.json"
    assert path.exists(), "semantic_vector.json is missing"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert "dimensions" in data
    dims = data["dimensions"]
    assert "compassion" in dims
    assert "safety_bias" in dims
