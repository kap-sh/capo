"""Generated from Smithy shape ``com.amazonaws.apigateway#LocationStatusType``."""

from typing import Literal, TypeAlias

LocationStatusType: TypeAlias = Literal[
    "DOCUMENTED",
    "UNDOCUMENTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LocationStatusType) -> str:
    return value
