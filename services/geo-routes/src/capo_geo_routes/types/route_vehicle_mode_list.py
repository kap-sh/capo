"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteVehicleModeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_vehicle_mode

RouteVehicleModeList: TypeAlias = list[
    "capo_geo_routes.types.route_vehicle_mode.RouteVehicleMode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteVehicleModeList) -> list:
    import capo_geo_routes.types.route_vehicle_mode

    out: list = []
    for item in value:
        out.append(capo_geo_routes.types.route_vehicle_mode._serialize_json(item))
    return out


def _redact_sensitive(value: RouteVehicleModeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
