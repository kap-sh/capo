"""Generated from Smithy shape ``com.amazonaws.appmesh#MeshList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.mesh_ref

MeshList: TypeAlias = list["capo_app_mesh.types.mesh_ref.MeshRef"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MeshList:
    import capo_app_mesh.types.mesh_ref

    out: MeshList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.mesh_ref._deserialize_json(item))
    return out
