"""Generated from Smithy shape ``com.amazonaws.appmesh#DeleteMeshInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.resource_name


class DeleteMeshInput(TypedDict, closed=True):
    mesh_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the service mesh to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMeshInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMeshInput:
    out: DeleteMeshInput = {}  # type: ignore[typeddict-item]
    if data.get("meshName") is not None:
        out["mesh_name"] = data["meshName"]
    else:
        out["mesh_name"] = ""
    return out
