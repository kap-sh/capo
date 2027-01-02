"""Generated from Smithy shape ``com.amazonaws.appmesh#DeleteMeshOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.mesh_data


class DeleteMeshOutput(TypedDict, closed=True):
    mesh: "capo_app_mesh.types.mesh_data.MeshData"
    """<p>The service mesh that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteMeshOutput:
    out: DeleteMeshOutput = {}  # type: ignore[typeddict-item]
    if data.get("mesh") is not None:
        import capo_app_mesh.types.mesh_data

        out["mesh"] = capo_app_mesh.types.mesh_data._deserialize_json(data["mesh"])
    else:
        raise DeserializationError("DeleteMeshOutput.mesh required")
    return out
