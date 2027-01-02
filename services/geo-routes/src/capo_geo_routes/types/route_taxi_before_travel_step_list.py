"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiBeforeTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_taxi_before_travel_step

RouteTaxiBeforeTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_taxi_before_travel_step.RouteTaxiBeforeTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTaxiBeforeTravelStepList:
    import capo_geo_routes.types.route_taxi_before_travel_step

    out: RouteTaxiBeforeTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_taxi_before_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteTaxiBeforeTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_taxi_before_travel_step

    return [
        capo_geo_routes.types.route_taxi_before_travel_step._redact_sensitive(item)
        for item in value
    ]
