"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteFerryBeforeTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_ferry_before_travel_step

RouteFerryBeforeTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_ferry_before_travel_step.RouteFerryBeforeTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteFerryBeforeTravelStepList:
    import capo_geo_routes.types.route_ferry_before_travel_step

    out: RouteFerryBeforeTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_ferry_before_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteFerryBeforeTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_ferry_before_travel_step

    return [
        capo_geo_routes.types.route_ferry_before_travel_step._redact_sensitive(item)
        for item in value
    ]
