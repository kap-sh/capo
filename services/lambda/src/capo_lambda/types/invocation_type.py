"""Generated from Smithy shape ``com.amazonaws.lambda#InvocationType``."""

from typing import Literal, TypeAlias

InvocationType: TypeAlias = Literal[
    "Event",
    "RequestResponse",
    "DryRun",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InvocationType) -> str:
    return value
