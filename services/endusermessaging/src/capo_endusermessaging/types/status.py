"""Generated from Smithy shape ``com.amazonaws.endusermessaging#Status``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a brand profile.</p>"""
Status: TypeAlias = Literal[
    "ACTIVE",
    "BLOCKED",
    "PAUSED",
    "CANCELLED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: Status) -> str:
    return value


def deserialize_json(data: str) -> Status:
    return cast(Status, data)
