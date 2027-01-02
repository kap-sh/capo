"""Generated from Smithy shape ``com.amazonaws.lakeformation#FieldNameString``."""

from typing import Literal, TypeAlias

FieldNameString: TypeAlias = Literal[
    "RESOURCE_ARN",
    "ROLE_ARN",
    "LAST_MODIFIED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldNameString) -> str:
    return value
