"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianNoticeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pedestrian_notice

RoutePedestrianNoticeList: TypeAlias = list[
    "capo_geo_routes.types.route_pedestrian_notice.RoutePedestrianNotice"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RoutePedestrianNoticeList:
    import capo_geo_routes.types.route_pedestrian_notice

    out: RoutePedestrianNoticeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_pedestrian_notice.deserialize_json(item))
    return out
