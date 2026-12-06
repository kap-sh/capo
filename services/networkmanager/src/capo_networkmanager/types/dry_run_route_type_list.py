"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunRouteTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.route_type

DryRunRouteTypeList: TypeAlias = list["capo_networkmanager.types.route_type.RouteType"]


# --- restJson1 ser/de ---
def serialize_json(value: DryRunRouteTypeList) -> list:
    import capo_networkmanager.types.route_type

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.route_type.serialize_json(item))
    return out


def deserialize_json(data: list) -> DryRunRouteTypeList:
    import capo_networkmanager.types.route_type

    out: DryRunRouteTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.route_type.deserialize_json(item))
    return out
