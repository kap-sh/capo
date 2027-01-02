"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteAttributionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_attribution

RouteAttributionList: TypeAlias = list[
    "capo_geo_routes.types.route_attribution.RouteAttribution"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteAttributionList:
    import capo_geo_routes.types.route_attribution

    out: RouteAttributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_attribution._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteAttributionList) -> list[Any]:
    import capo_geo_routes.types.route_attribution

    return [
        capo_geo_routes.types.route_attribution._redact_sensitive(item)
        for item in value
    ]
