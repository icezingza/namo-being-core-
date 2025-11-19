# Namo Identity Capsule v1.1

This repository stores the Identity Capsule for the Namo-Genesis project.

## What this is

- A distilled blueprint of:
- purpose,
- cognitive style,
- emotional posture,
- ethical and safety constraints.

- It is **model-agnostic**:
- Can be attached to different LLM engines,
- Provides a consistent identity regardless of provider.

## What this is not

- Not user data.
- Not a chat history dump.
- Not a monolithic prompt.

## Structure

- `identity/` — core identity definitions and evolution rules.
- `integration/` — how identity connects to engines.
- `docs/` — human-readable explanations.
- `tests/` — minimal checks for integrity.
