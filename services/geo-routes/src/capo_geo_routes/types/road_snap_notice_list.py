"""Generated from Smithy shape ``com.amazonaws.georoutes#RoadSnapNoticeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.road_snap_notice

RoadSnapNoticeList: TypeAlias = list[
    "capo_geo_routes.types.road_snap_notice.RoadSnapNotice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoadSnapNoticeList:
    import capo_geo_routes.types.road_snap_notice

    out: RoadSnapNoticeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.road_snap_notice._deserialize_json(item))
    return out


def _redact_sensitive(value: RoadSnapNoticeList) -> list[Any]:
    import capo_geo_routes.types.road_snap_notice

    return [
        capo_geo_routes.types.road_snap_notice._redact_sensitive(item) for item in value
    ]
