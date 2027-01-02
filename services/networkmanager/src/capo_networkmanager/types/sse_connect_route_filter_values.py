"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.filter_value

SseConnectRouteFilterValues: TypeAlias = list[
    "capo_networkmanager.types.filter_value.FilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SseConnectRouteFilterValues) -> list:
    return list(value)
