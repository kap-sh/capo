"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteFerrySpanList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_ferry_span

RouteFerrySpanList: TypeAlias = list[
    "capo_geo_routes.types.route_ferry_span.RouteFerrySpan"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteFerrySpanList:
    import capo_geo_routes.types.route_ferry_span

    out: RouteFerrySpanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_ferry_span._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteFerrySpanList) -> list[Any]:
    import capo_geo_routes.types.route_ferry_span

    return [
        capo_geo_routes.types.route_ferry_span._redact_sensitive(item) for item in value
    ]
