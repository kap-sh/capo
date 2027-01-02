"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteIntermodalEnabledLegsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_intermodal_enabled_legs

RouteIntermodalEnabledLegsList: TypeAlias = list[
    "capo_geo_routes.types.route_intermodal_enabled_legs.RouteIntermodalEnabledLegs"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteIntermodalEnabledLegsList) -> list:
    import capo_geo_routes.types.route_intermodal_enabled_legs

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.route_intermodal_enabled_legs._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteIntermodalEnabledLegsList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
