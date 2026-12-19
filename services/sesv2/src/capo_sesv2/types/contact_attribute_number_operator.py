"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeNumberOperator``."""

from typing import Literal, TypeAlias, cast

"""<p>The operator to apply to a number attribute: <code>EQUALS</code>, <code>NOT_EQUALS</code>, <code>GREATER_THAN</code>, <code>GREATER_THAN_OR_EQUAL</code>, <code>LESS_THAN</code>, or <code>LESS_THAN_OR_EQUAL</code>.</p>"""
ContactAttributeNumberOperator: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
    "GREATER_THAN",
    "GREATER_THAN_OR_EQUAL",
    "LESS_THAN",
    "LESS_THAN_OR_EQUAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeNumberOperator) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributeNumberOperator:
    return cast(ContactAttributeNumberOperator, data)
