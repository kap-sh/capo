"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitNoticeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_notice

RouteTransitNoticeList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_notice.RouteTransitNotice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitNoticeList:
    import capo_geo_routes.types.route_transit_notice

    out: RouteTransitNoticeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_transit_notice._deserialize_json(item))
    return out
