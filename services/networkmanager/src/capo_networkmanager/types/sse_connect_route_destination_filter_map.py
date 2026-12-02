"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteDestinationFilterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.filter_name
    import capo_networkmanager.types.sse_connect_route_filter_values

SseConnectRouteDestinationFilterMap: TypeAlias = dict[
    "capo_networkmanager.types.filter_name.FilterName",
    "capo_networkmanager.types.sse_connect_route_filter_values.SseConnectRouteFilterValues",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: SseConnectRouteDestinationFilterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_networkmanager.types.sse_connect_route_filter_values

        out[key] = (
            capo_networkmanager.types.sse_connect_route_filter_values.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> SseConnectRouteDestinationFilterMap:
    out: SseConnectRouteDestinationFilterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_networkmanager.types.sse_connect_route_filter_values

        out[key] = (
            capo_networkmanager.types.sse_connect_route_filter_values.deserialize_json(
                value
            )
        )
    return out
