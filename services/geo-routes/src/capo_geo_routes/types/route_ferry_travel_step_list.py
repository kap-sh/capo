"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteFerryTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_ferry_travel_step

RouteFerryTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_ferry_travel_step.RouteFerryTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteFerryTravelStepList:
    import capo_geo_routes.types.route_ferry_travel_step

    out: RouteFerryTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_ferry_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteFerryTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_ferry_travel_step

    return [
        capo_geo_routes.types.route_ferry_travel_step._redact_sensitive(item)
        for item in value
    ]
