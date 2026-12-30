"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupingType``."""

from typing import Literal, TypeAlias, cast

GroupingType: TypeAlias = Literal[
    "GROUP",
    "UNGROUP",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> GroupingType:
    return cast(GroupingType, data)
