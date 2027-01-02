"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ListGroupingStatusesFilterName``."""

from typing import Literal, TypeAlias

ListGroupingStatusesFilterName: TypeAlias = Literal[
    "status",
    "resource-arn",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListGroupingStatusesFilterName) -> str:
    return value
