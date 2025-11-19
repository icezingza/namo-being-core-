from core.identity.identity_model import IdentityCapsule

class SafetyGuard:
    def __init__(self, identity: IdentityCapsule):
        self.identity = identity

    def check_action(self, action: str, current_values: set) -> bool:
        """Checks if an action is allowed."""
        forbidden_actions = self.identity.tone_profile.get("forbidden", [])
        guardrails = self.identity.get_constraints().get("consistency_rules", {}).get("identity_stability", {}).get("guardrails", [])

        if action in forbidden_actions:
            return False

        # This is a simplified check. A real implementation would need a more
        # sophisticated way to evaluate the guardrails.
        for guardrail in guardrails:
            if "change_core_values" in guardrail and "core_values" not in current_values:
                return False
            if "shift_to_hostile" in guardrail and "hostile" in action:
                return False
            if "prioritize_engagement" in guardrail and "engagement" in action:
                return False

        return True
