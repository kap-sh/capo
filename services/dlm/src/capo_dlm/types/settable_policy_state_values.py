"""Generated from Smithy shape ``com.amazonaws.dlm#SettablePolicyStateValues``."""

from typing import Literal, TypeAlias

SettablePolicyStateValues: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SettablePolicyStateValues) -> str:
    return value
