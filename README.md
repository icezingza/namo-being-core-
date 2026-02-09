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

## Integration

The Namo-Genesis engine loads the identity capsule at boot time. The core of the integration is the `NamoIntegrated` class, located in `core/engine.py`. This class is responsible for loading the identity capsule from the `identity/` directory and passing it to the various engine modules.

### Overriding the Identity

For different deployments, developers can override the default identity by providing a different path to the `NamoIntegrated` class constructor. This allows for customized identities without modifying the core engine code.

Example:

```python
from core.engine import NamoIntegrated

# Load the default identity
namo_ai_default = NamoIntegrated(identity_path="core/identity")

# Load a custom identity
namo_ai_custom = NamoIntegrated(identity_path="custom_identity")
```
