"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeExistenceOperator``."""

from typing import Literal, TypeAlias

"""<p>The operator that tests whether a contact has an attribute: <code>EXISTS</code> or <code>NOT_EXISTS</code>.</p>"""
ContactAttributeExistenceOperator: TypeAlias = Literal[
    "EXISTS",
    "NOT_EXISTS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeExistenceOperator) -> str:
    return value
