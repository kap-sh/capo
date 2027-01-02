"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiNoticeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_taxi_notice

RouteTaxiNoticeList: TypeAlias = list[
    "capo_geo_routes.types.route_taxi_notice.RouteTaxiNotice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTaxiNoticeList:
    import capo_geo_routes.types.route_taxi_notice

    out: RouteTaxiNoticeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_taxi_notice._deserialize_json(item))
    return out
