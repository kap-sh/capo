"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeBooleanOperator``."""

from typing import Literal, TypeAlias

"""<p>The operator to apply to a boolean attribute: <code>IS_TRUE</code> or <code>IS_FALSE</code>.</p>"""
ContactAttributeBooleanOperator: TypeAlias = Literal[
    "IS_TRUE",
    "IS_FALSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeBooleanOperator) -> str:
    return value
