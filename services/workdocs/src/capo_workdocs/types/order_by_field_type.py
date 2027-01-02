"""Generated from Smithy shape ``com.amazonaws.workdocs#OrderByFieldType``."""

from typing import Literal, TypeAlias

OrderByFieldType: TypeAlias = Literal[
    "RELEVANCE",
    "NAME",
    "SIZE",
    "CREATED_TIMESTAMP",
    "MODIFIED_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrderByFieldType) -> str:
    return value
