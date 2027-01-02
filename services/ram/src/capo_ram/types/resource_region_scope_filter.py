"""Generated from Smithy shape ``com.amazonaws.ram#ResourceRegionScopeFilter``."""

from typing import Literal, TypeAlias

ResourceRegionScopeFilter: TypeAlias = Literal[
    "ALL",
    "REGIONAL",
    "GLOBAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceRegionScopeFilter) -> str:
    return value
