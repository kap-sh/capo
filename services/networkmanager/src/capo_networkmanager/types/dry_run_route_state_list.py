"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.route_state

DryRunRouteStateList: TypeAlias = list[
    "capo_networkmanager.types.route_state.RouteState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunRouteStateList) -> list:
    import capo_networkmanager.types.route_state

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.route_state._serialize_json(item))
    return out
