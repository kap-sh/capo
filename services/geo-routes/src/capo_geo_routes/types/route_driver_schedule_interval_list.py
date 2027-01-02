"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteDriverScheduleIntervalList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_driver_schedule_interval

RouteDriverScheduleIntervalList: TypeAlias = list[
    "capo_geo_routes.types.route_driver_schedule_interval.RouteDriverScheduleInterval"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteDriverScheduleIntervalList) -> list:
    import capo_geo_routes.types.route_driver_schedule_interval

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.route_driver_schedule_interval._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteDriverScheduleIntervalList) -> list[Any]:
    import capo_geo_routes.types.route_driver_schedule_interval

    return [
        capo_geo_routes.types.route_driver_schedule_interval._redact_sensitive(item)
        for item in value
    ]
