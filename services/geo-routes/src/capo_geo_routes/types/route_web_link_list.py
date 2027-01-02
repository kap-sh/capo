"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteWebLinkList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_web_link

RouteWebLinkList: TypeAlias = list["capo_geo_routes.types.route_web_link.RouteWebLink"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteWebLinkList:
    import capo_geo_routes.types.route_web_link

    out: RouteWebLinkList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_web_link._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteWebLinkList) -> list[Any]:
    import capo_geo_routes.types.route_web_link

    return [
        capo_geo_routes.types.route_web_link._redact_sensitive(item) for item in value
    ]
