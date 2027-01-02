"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpRouteHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.http_route_header

HttpRouteHeaders: TypeAlias = list[
    "capo_app_mesh.types.http_route_header.HttpRouteHeader"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpRouteHeaders) -> list:
    import capo_app_mesh.types.http_route_header

    out: list = []
    for item in value:
        out.append(capo_app_mesh.types.http_route_header._serialize_json(item))
    return out


def _deserialize_json(data: list) -> HttpRouteHeaders:
    import capo_app_mesh.types.http_route_header

    out: HttpRouteHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.http_route_header._deserialize_json(item))
    return out
