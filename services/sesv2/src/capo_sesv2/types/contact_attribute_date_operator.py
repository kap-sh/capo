"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeDateOperator``."""

from typing import Literal, TypeAlias

"""<p>The operator to apply to a date attribute: <code>BEFORE</code> or <code>AFTER</code>.</p>"""
ContactAttributeDateOperator: TypeAlias = Literal[
    "BEFORE",
    "AFTER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeDateOperator) -> str:
    return value
