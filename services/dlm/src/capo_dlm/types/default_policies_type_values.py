"""Generated from Smithy shape ``com.amazonaws.dlm#DefaultPoliciesTypeValues``."""

from typing import Literal, TypeAlias

DefaultPoliciesTypeValues: TypeAlias = Literal[
    "VOLUME",
    "INSTANCE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultPoliciesTypeValues) -> str:
    return value
