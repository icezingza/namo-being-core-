import yaml
import json
from pathlib import Path
from typing import Dict, Any
from core.identity.identity_model import IdentityCapsule

def load_identity_capsule(path: str) -> IdentityCapsule:
    """Loads the identity capsule from the specified path."""
    base_path = Path(path)

    core_identity = _load_yaml(base_path / "core_identity.yaml")
    semantic_vector = _load_json(base_path / "semantic_vector.json")
    consistency_matrix = _load_yaml(base_path / "consistency_matrix.yaml")
    evolution_rules = _load_yaml(base_path / "evolution_rules.yaml")

    project_identity = core_identity.get("project", {})
    return IdentityCapsule(
        purpose=project_identity.get("purpose", ""),
        tone_profile=core_identity.get("namo_identity", {}).get("behavior", {}),
        semantic_bias_vector=semantic_vector,
        guardrails=consistency_matrix,
        evolution_rules=evolution_rules
    )

def _load_yaml(path: Path) -> Dict[str, Any]:
    """Loads a YAML file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        return {}

def _load_json(path: Path) -> Dict[str, Any]:
    """Loads a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
