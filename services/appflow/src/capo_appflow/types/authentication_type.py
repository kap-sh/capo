"""Generated from Smithy shape ``com.amazonaws.appflow#AuthenticationType``."""

from typing import Literal, TypeAlias

AuthenticationType: TypeAlias = Literal[
    "OAUTH2",
    "APIKEY",
    "BASIC",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthenticationType) -> str:
    return value
