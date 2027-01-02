"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyValidationMode``."""

from typing import Literal, TypeAlias

PolicyValidationMode: TypeAlias = Literal[
    "FAIL_ON_ANY_FINDINGS",
    "IGNORE_ALL_FINDINGS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyValidationMode) -> str:
    return value
