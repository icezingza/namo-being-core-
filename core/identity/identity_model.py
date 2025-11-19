from typing import Dict, Any

class IdentityCapsule:
    def __init__(self,
                 purpose: str,
                 tone_profile: Dict[str, Any],
                 semantic_bias_vector: Dict[str, Any],
                 guardrails: Dict[str, Any],
                 evolution_rules: Dict[str, Any]):
        self.purpose = purpose
        self.tone_profile = tone_profile
        self.semantic_bias_vector = semantic_bias_vector
        self.guardrails = guardrails
        self.evolution_rules = evolution_rules

    def get_tone(self, emotion_state: str) -> str:
        """Returns the appropriate tone for a given emotion state."""
        return self.tone_profile.get("tone", {}).get(emotion_state, "neutral")

    def get_constraints(self) -> Dict[str, Any]:
        """Returns the guardrails and constraints."""
        return self.guardrails

    def get_bias_vector(self) -> Dict[str, Any]:
        """Returns the semantic bias vector."""
        return self.semantic_bias_vector

    def get_allowed_evolution(self) -> Dict[str, Any]:
        """Returns the evolution rules."""
        return self.evolution_rules
