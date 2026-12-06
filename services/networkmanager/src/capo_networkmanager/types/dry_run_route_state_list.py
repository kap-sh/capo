"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.route_state

DryRunRouteStateList: TypeAlias = list[
    "capo_networkmanager.types.route_state.RouteState"
]


# --- restJson1 ser/de ---
def serialize_json(value: DryRunRouteStateList) -> list:
    import capo_networkmanager.types.route_state

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.route_state.serialize_json(item))
    return out


def deserialize_json(data: list) -> DryRunRouteStateList:
    import capo_networkmanager.types.route_state

    out: DryRunRouteStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.route_state.deserialize_json(item))
    return out
