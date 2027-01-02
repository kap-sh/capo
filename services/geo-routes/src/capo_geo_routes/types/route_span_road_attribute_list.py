"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteSpanRoadAttributeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_span_road_attribute

RouteSpanRoadAttributeList: TypeAlias = list[
    "capo_geo_routes.types.route_span_road_attribute.RouteSpanRoadAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteSpanRoadAttributeList:
    import capo_geo_routes.types.route_span_road_attribute

    out: RouteSpanRoadAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_span_road_attribute._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteSpanRoadAttributeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
