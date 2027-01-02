"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.route_type

DryRunRouteTypeList: TypeAlias = list["capo_networkmanager.types.route_type.RouteType"]


# --- restJson1 ser/de ---
def _serialize_json(value: DryRunRouteTypeList) -> list:
    import capo_networkmanager.types.route_type

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.route_type._serialize_json(item))
    return out
