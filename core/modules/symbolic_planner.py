from core.identity.identity_model import IdentityCapsule

class SymbolicPlanner:
    def __init__(self, identity: IdentityCapsule):
        self.identity = identity

    def select_strategy(self, strategies: dict) -> str:
        """Selects a strategy based on the identity's purpose and evolution rules."""
        purpose = self.identity.purpose
        evolution_rules = self.identity.get_allowed_evolution()
        allowed_changes = evolution_rules.get("evolution", {}).get("allowed_changes", [])
        identity_priorities = self.identity.tone_profile.get("priorities", [])

        # Prioritize strategies that align with the purpose, allowed changes, and identity priorities
        for strategy, description in strategies.items():
            if (purpose in description and
                    any(change in description for change in allowed_changes) and
                    any(priority in description for priority in identity_priorities)):
                return strategy

        # If no specific strategy is found, return a default one
        return "default_strategy"
