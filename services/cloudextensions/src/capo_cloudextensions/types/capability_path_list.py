"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CapabilityPathList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_path

CapabilityPathList: TypeAlias = list[
    "capo_cloudextensions.types.capability_path.CapabilityPath"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityPathList) -> list:
    return list(value)
