"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianAfterTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pedestrian_after_travel_step

RoutePedestrianAfterTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_pedestrian_after_travel_step.RoutePedestrianAfterTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutePedestrianAfterTravelStepList:
    import capo_geo_routes.types.route_pedestrian_after_travel_step

    out: RoutePedestrianAfterTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_pedestrian_after_travel_step._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RoutePedestrianAfterTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_pedestrian_after_travel_step

    return [
        capo_geo_routes.types.route_pedestrian_after_travel_step._redact_sensitive(item)
        for item in value
    ]
