"""Generated from Smithy shape ``com.amazonaws.datazone#AcceptRuleBehavior``."""

from typing import Literal, TypeAlias

AcceptRuleBehavior: TypeAlias = Literal[
    "ALL",
    "NONE",
]


# --- restJson1 ser/de ---
def serialize_json(value: AcceptRuleBehavior) -> str:
    return value
