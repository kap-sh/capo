"""Generated from Smithy shape ``com.amazonaws.appmonetization#RequestScope``."""

from typing import Literal, TypeAlias

"""The environment a request applies to."""
RequestScope: TypeAlias = Literal[
    "sandbox",
    "live",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequestScope) -> str:
    return value
