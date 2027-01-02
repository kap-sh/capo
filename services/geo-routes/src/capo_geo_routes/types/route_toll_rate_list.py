"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollRateList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_toll_rate

RouteTollRateList: TypeAlias = list[
    "capo_geo_routes.types.route_toll_rate.RouteTollRate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTollRateList:
    import capo_geo_routes.types.route_toll_rate

    out: RouteTollRateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_toll_rate._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteTollRateList) -> list[Any]:
    import capo_geo_routes.types.route_toll_rate

    return [
        capo_geo_routes.types.route_toll_rate._redact_sensitive(item) for item in value
    ]
