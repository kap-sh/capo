"""Generated from Smithy shape ``com.amazonaws.endusermessaging#OnAttributeConflict``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies how to resolve a conflict between a value in a registration and an existing value in a brand profile attribute.</p>"""
OnAttributeConflict: TypeAlias = Literal[
    "REPLACE",
    "PRESERVE",
]


# --- restJson1 ser/de ---
def serialize_json(value: OnAttributeConflict) -> str:
    return value


def deserialize_json(data: str) -> OnAttributeConflict:
    return cast(OnAttributeConflict, data)
