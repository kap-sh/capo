"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RequireConfirmation``."""

from typing import Literal, TypeAlias

RequireConfirmation: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequireConfirmation) -> str:
    return value
