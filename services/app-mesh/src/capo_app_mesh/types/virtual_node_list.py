"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_node_ref

VirtualNodeList: TypeAlias = list["capo_app_mesh.types.virtual_node_ref.VirtualNodeRef"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VirtualNodeList:
    import capo_app_mesh.types.virtual_node_ref

    out: VirtualNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.virtual_node_ref._deserialize_json(item))
    return out
