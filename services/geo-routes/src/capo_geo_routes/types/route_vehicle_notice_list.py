"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteVehicleNoticeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_vehicle_notice

RouteVehicleNoticeList: TypeAlias = list[
    "capo_geo_routes.types.route_vehicle_notice.RouteVehicleNotice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteVehicleNoticeList:
    import capo_geo_routes.types.route_vehicle_notice

    out: RouteVehicleNoticeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_vehicle_notice._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteVehicleNoticeList) -> list[Any]:
    import capo_geo_routes.types.route_vehicle_notice

    return [
        capo_geo_routes.types.route_vehicle_notice._redact_sensitive(item)
        for item in value
    ]
