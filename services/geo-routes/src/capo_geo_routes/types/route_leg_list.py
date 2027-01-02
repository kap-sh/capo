"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteLegList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_leg

RouteLegList: TypeAlias = list["capo_geo_routes.types.route_leg.RouteLeg"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteLegList:
    import capo_geo_routes.types.route_leg

    out: RouteLegList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_leg._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteLegList) -> list[Any]:
    import capo_geo_routes.types.route_leg

    return [capo_geo_routes.types.route_leg._redact_sensitive(item) for item in value]
