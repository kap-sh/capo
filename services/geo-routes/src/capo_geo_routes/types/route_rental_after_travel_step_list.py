"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteRentalAfterTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_rental_after_travel_step

RouteRentalAfterTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_rental_after_travel_step.RouteRentalAfterTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteRentalAfterTravelStepList:
    import capo_geo_routes.types.route_rental_after_travel_step

    out: RouteRentalAfterTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_rental_after_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteRentalAfterTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_rental_after_travel_step

    return [
        capo_geo_routes.types.route_rental_after_travel_step._redact_sensitive(item)
        for item in value
    ]
