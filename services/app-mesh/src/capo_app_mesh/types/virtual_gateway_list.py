"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualGatewayList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_ref

VirtualGatewayList: TypeAlias = list[
    "capo_app_mesh.types.virtual_gateway_ref.VirtualGatewayRef"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VirtualGatewayList:
    import capo_app_mesh.types.virtual_gateway_ref

    out: VirtualGatewayList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.virtual_gateway_ref._deserialize_json(item))
    return out
