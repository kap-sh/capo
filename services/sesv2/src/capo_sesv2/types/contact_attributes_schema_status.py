"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesSchemaStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an attribute in the contact attributes schema of a contact list: <code>PENDING</code> or <code>ACTIVE</code>.</p>"""
ContactAttributesSchemaStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributesSchemaStatus) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributesSchemaStatus:
    return cast(ContactAttributesSchemaStatus, data)
