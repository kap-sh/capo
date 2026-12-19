"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a contact attribute: <code>STRING</code>, <code>NUMBER</code>, <code>BOOLEAN</code>, or <code>DATE</code>.</p>"""
ContactAttributeType: TypeAlias = Literal[
    "STRING",
    "NUMBER",
    "BOOLEAN",
    "DATE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeType) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributeType:
    return cast(ContactAttributeType, data)
