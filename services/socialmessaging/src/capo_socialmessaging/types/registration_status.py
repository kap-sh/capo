"""Generated from Smithy shape ``com.amazonaws.socialmessaging#RegistrationStatus``."""

from typing import Literal, TypeAlias, cast

RegistrationStatus: TypeAlias = Literal[
    "COMPLETE",
    "INCOMPLETE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> RegistrationStatus:
    return cast(RegistrationStatus, data)
