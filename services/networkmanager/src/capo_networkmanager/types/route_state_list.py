"""Generated from Smithy shape ``com.amazonaws.networkmanager#RouteStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.route_state

RouteStateList: TypeAlias = list["capo_networkmanager.types.route_state.RouteState"]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteStateList) -> list:
    import capo_networkmanager.types.route_state

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.route_state._serialize_json(item))
    return out
