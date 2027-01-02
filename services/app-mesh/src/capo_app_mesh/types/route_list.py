"""Generated from Smithy shape ``com.amazonaws.appmesh#RouteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.route_ref

RouteList: TypeAlias = list["capo_app_mesh.types.route_ref.RouteRef"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteList:
    import capo_app_mesh.types.route_ref

    out: RouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.route_ref._deserialize_json(item))
    return out
