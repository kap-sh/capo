"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AcceptanceStatus``."""

from typing import Literal, TypeAlias, cast

AcceptanceStatus: TypeAlias = Literal[
    "ACCEPTED",
    "WITHDRAWN",
    "REVOKED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptanceStatus) -> str:
    return value


def _deserialize_json(data: str) -> AcceptanceStatus:
    return cast(AcceptanceStatus, data)
