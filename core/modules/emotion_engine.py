from core.identity.identity_model import IdentityCapsule

class EmotionEngine:
    def __init__(self, identity: IdentityCapsule):
        self.identity = identity

    def process_emotion(self, emotion_state: str, base_emotion_weight: float) -> float:
        """Processes the emotion and returns the weighted emotion."""
        bias_vector = self.identity.get_bias_vector()
        compassion_bias = bias_vector.get("dimensions", {}).get("compassion", 0)

        # Apply the compassion bias to the base emotion weight
        weighted_emotion = base_emotion_weight + (base_emotion_weight * compassion_bias)

        return weighted_emotion
