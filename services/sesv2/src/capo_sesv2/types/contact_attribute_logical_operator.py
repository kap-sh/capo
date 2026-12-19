"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeLogicalOperator``."""

from typing import Literal, TypeAlias, cast

"""<p>The operator that combines filter groups or expressions: <code>AND</code> or <code>OR</code>.</p>"""
ContactAttributeLogicalOperator: TypeAlias = Literal[
    "AND",
    "OR",
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeLogicalOperator) -> str:
    return value


def deserialize_json(data: str) -> ContactAttributeLogicalOperator:
    return cast(ContactAttributeLogicalOperator, data)
