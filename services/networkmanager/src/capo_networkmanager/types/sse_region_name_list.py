"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRegionNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code

SseRegionNameList: TypeAlias = list[
    "capo_networkmanager.types.external_region_code.ExternalRegionCode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SseRegionNameList) -> list:
    return list(value)
