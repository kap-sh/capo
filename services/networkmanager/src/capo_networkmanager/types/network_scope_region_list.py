"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopeRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code

NetworkScopeRegionList: TypeAlias = list[
    "capo_networkmanager.types.external_region_code.ExternalRegionCode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkScopeRegionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NetworkScopeRegionList:
    return [item for item in data if item is not None]
