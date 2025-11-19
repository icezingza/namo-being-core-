import pytest
from core.identity.loader import load_identity_capsule
from core.engine import NamoAI

def test_load_identity_capsule():
    """Tests the loading of the identity capsule."""
    identity_capsule = load_identity_capsule("core/identity")
    assert identity_capsule.purpose is not None
    assert identity_capsule.tone_profile is not None
    assert identity_capsule.semantic_bias_vector is not None
    assert identity_capsule.guardrails is not None
    assert identity_capsule.evolution_rules is not None

def test_namo_ai_initialization():
    """Tests the initialization of the NamoAI class."""
    namo_ai = NamoAI("core/identity")
    assert namo_ai.identity is not None
    assert namo_ai.emotion_engine is not None
    assert namo_ai.reasoning_core is not None
    assert namo_ai.safety_guard is not None
    assert namo_ai.symbolic_planner is not None
