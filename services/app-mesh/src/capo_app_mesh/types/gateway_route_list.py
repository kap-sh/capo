"""Generated from Smithy shape ``com.amazonaws.appmesh#GatewayRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.gateway_route_ref

GatewayRouteList: TypeAlias = list[
    "capo_app_mesh.types.gateway_route_ref.GatewayRouteRef"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewayRouteList:
    import capo_app_mesh.types.gateway_route_ref

    out: GatewayRouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.gateway_route_ref._deserialize_json(item))
    return out
