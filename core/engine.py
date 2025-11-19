from core.identity.loader import load_identity_capsule
from core.modules.emotion_engine import EmotionEngine
from core.modules.reasoning_core import ReasoningCore
from core.modules.safety_guard import SafetyGuard
from core.modules.symbolic_planner import SymbolicPlanner

class NamoAI:
    def __init__(self, identity_path: str):
        """Initializes the NamoAI engine."""
        self.identity = load_identity_capsule(identity_path)

        # Initialize engine layers
        self.emotion_engine = EmotionEngine(self.identity)
        self.reasoning_core = ReasoningCore(self.identity)
        self.safety_guard = SafetyGuard(self.identity)
        self.symbolic_planner = SymbolicPlanner(self.identity)

    def start(self):
        """Starts the NamoAI engine."""
        if self.identity.purpose:
            print(f"[Identity] Capsule v1.1 loaded successfully")
        else:
            print(f"[Identity] WARNING: Missing fields")

if __name__ == "__main__":
    namo_ai = NamoAI(identity_path="core/identity")
    namo_ai.start()
