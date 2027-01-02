"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ResourceFilterName``."""

from typing import Literal, TypeAlias

ResourceFilterName: TypeAlias = Literal["resource-type",]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceFilterName) -> str:
    return value
