"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeStringOperator``."""

from typing import Literal, TypeAlias, cast

"""<p>The operator to apply to a string attribute: <code>EQUALS</code>, <code>NOT_EQUALS</code>, <code>CONTAINS</code>, or <code>NOT_CONTAINS</code>.</p>"""
ContactAttributeStringOperator: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
    "CONTAINS",
    "NOT_CONTAINS",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeStringOperator) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributeStringOperator:
    return cast(ContactAttributeStringOperator, data)
