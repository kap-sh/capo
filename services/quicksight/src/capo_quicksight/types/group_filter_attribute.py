"""Generated from Smithy shape ``com.amazonaws.quicksight#GroupFilterAttribute``."""

from typing import Literal, TypeAlias

GroupFilterAttribute: TypeAlias = Literal["GROUP_NAME",]


# --- restJson1 ser/de ---
def serialize_json(value: GroupFilterAttribute) -> str:
    return value
