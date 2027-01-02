"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListEventTypesFilterName``."""

from typing import Literal, TypeAlias

ListEventTypesFilterName: TypeAlias = Literal[
    "RESOURCE_TYPE",
    "SERVICE_NAME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListEventTypesFilterName) -> str:
    return value
