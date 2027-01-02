"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiModeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_taxi_mode

RouteTaxiModeList: TypeAlias = list[
    "capo_geo_routes.types.route_taxi_mode.RouteTaxiMode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteTaxiModeList) -> list:
    import capo_geo_routes.types.route_taxi_mode

    out: list = []
    for item in value:
        out.append(capo_geo_routes.types.route_taxi_mode._serialize_json(item))
    return out


def _redact_sensitive(value: RouteTaxiModeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
