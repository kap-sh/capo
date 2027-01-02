"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_taxi_travel_step

RouteTaxiTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_taxi_travel_step.RouteTaxiTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTaxiTravelStepList:
    import capo_geo_routes.types.route_taxi_travel_step

    out: RouteTaxiTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_taxi_travel_step._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteTaxiTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_taxi_travel_step

    return [
        capo_geo_routes.types.route_taxi_travel_step._redact_sensitive(item)
        for item in value
    ]
