"""Generated from Smithy shape ``com.amazonaws.chime#RegistrationStatus``."""

from typing import Literal, TypeAlias, cast

RegistrationStatus: TypeAlias = Literal[
    "Unregistered",
    "Registered",
    "Suspended",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RegistrationStatus:
    return cast(RegistrationStatus, data)
