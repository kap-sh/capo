"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pedestrian_travel_step

RoutePedestrianTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_pedestrian_travel_step.RoutePedestrianTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutePedestrianTravelStepList:
    import capo_geo_routes.types.route_pedestrian_travel_step

    out: RoutePedestrianTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_pedestrian_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RoutePedestrianTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_pedestrian_travel_step

    return [
        capo_geo_routes.types.route_pedestrian_travel_step._redact_sensitive(item)
        for item in value
    ]
