import math

def golden_ratio_blend(a: float, b: float) -> float:
    phi = (1 + math.sqrt(5)) / 2
    return (a * phi + b) / (phi + 1)

def harmonize_response(semantic_score, emotional_score, ethical_score):
    stage1 = golden_ratio_blend(semantic_score, emotional_score)
    final = golden_ratio_blend(stage1, ethical_score)
    return final
