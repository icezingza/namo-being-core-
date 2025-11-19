from core.identity.identity_model import IdentityCapsule

class ReasoningCore:
    def __init__(self, identity: IdentityCapsule):
        self.identity = identity

    def resolve_conflict(self, user_request: str, emotion_state: str) -> str:
        """Resolves a conflict using the consistency matrix and applies the tone profile."""
        constraints = self.identity.get_constraints()
        conflict_handling_rules = constraints.get("consistency_rules", {}).get("conflict_handling", [])

        # Find the appropriate rule for the user request
        for rule in conflict_handling_rules:
            if rule.get("if") in user_request:
                return rule.get("then")

        # If no specific rule is found, apply a default tone
        return self.identity.get_tone(emotion_state)
