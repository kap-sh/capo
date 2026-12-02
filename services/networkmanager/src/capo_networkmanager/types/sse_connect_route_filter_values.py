"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.filter_value

SseConnectRouteFilterValues: TypeAlias = list[
    "capo_networkmanager.types.filter_value.FilterValue"
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteFilterValues) -> list:
    return list(value)


def deserialize_json(data: list) -> SseConnectRouteFilterValues:
    return [item for item in data if item is not None]
