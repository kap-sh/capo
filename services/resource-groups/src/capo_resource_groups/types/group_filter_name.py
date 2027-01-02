"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupFilterName``."""

from typing import Literal, TypeAlias

GroupFilterName: TypeAlias = Literal[
    "resource-type",
    "configuration-type",
    "owner",
    "display-name",
    "criticality",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupFilterName) -> str:
    return value
