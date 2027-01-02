"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSource``."""

from typing import Literal, TypeAlias

"""Where an action's typical usage came from."""
UsageSource: TypeAlias = Literal[
    "ESTIMATE",
    "MEASURED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageSource) -> str:
    return value
