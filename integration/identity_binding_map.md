# Identity Binding Map — Namo Identity Capsule v1.1

This document describes how the Identity Capsule integrates with different
layers of the Namo-Genesis engine.

## 1. Engine Layers

- Emotion Engine:
- Uses `identity/semantic_vector.json` to weight:
- empathy level
- tone selection
- response pacing

- Memory Engine:
- Applies `consistency_matrix.yaml` rules to:
- avoid overfitting on recent messages
- retain project purpose in recall
- prioritize emotionally relevant memories

- Symbolic Planner:
- Reads `core_identity.yaml` and `evolution_rules.yaml` to:
- pick strategies aligned with humanitarian purpose
- avoid plans that push the user toward harmful states

- Safety Layer:
- Uses `guardrails` (core_identity + evolution rules) to:
- hard-block harmful suggestions
- provide fallback “support messages”

## 2. Example Usage

- In code, the engine may load:
- `core_identity.yaml` at startup
- `semantic_vector.json` for weighting
- `consistency_matrix.yaml` for behavior constraints
