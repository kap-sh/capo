"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeDateOperator``."""

from typing import Literal, TypeAlias, cast

"""<p>The operator to apply to a date attribute: <code>BEFORE</code> or <code>AFTER</code>.</p>"""
ContactAttributeDateOperator: TypeAlias = Literal[
    "BEFORE",
    "AFTER",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeDateOperator) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributeDateOperator:
    return cast(ContactAttributeDateOperator, data)
