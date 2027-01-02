"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualServiceData``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.resource_metadata
    import capo_app_mesh.types.resource_name
    import capo_app_mesh.types.service_name
    import capo_app_mesh.types.virtual_service_spec
    import capo_app_mesh.types.virtual_service_status


class VirtualServiceData(TypedDict, closed=True):
    mesh_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the service mesh that the virtual service resides in.</p>"""
    virtual_service_name: "capo_app_mesh.types.service_name.ServiceName"
    """<p>The name of the virtual service.</p>"""
    spec: "capo_app_mesh.types.virtual_service_spec.VirtualServiceSpec"
    """<p>The specifications of the virtual service.</p>"""
    metadata: "capo_app_mesh.types.resource_metadata.ResourceMetadata"
    status: "capo_app_mesh.types.virtual_service_status.VirtualServiceStatus"
    """<p>The current status of the virtual service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VirtualServiceData:
    out: VirtualServiceData = {}  # type: ignore[typeddict-item]
    if data.get("meshName") is not None:
        out["mesh_name"] = data["meshName"]
    else:
        out["mesh_name"] = ""
    if data.get("virtualServiceName") is not None:
        out["virtual_service_name"] = data["virtualServiceName"]
    else:
        out["virtual_service_name"] = ""
    if data.get("spec") is not None:
        import capo_app_mesh.types.virtual_service_spec

        out["spec"] = capo_app_mesh.types.virtual_service_spec._deserialize_json(
            data["spec"]
        )
    else:
        raise DeserializationError("VirtualServiceData.spec required")
    if data.get("metadata") is not None:
        import capo_app_mesh.types.resource_metadata

        out["metadata"] = capo_app_mesh.types.resource_metadata._deserialize_json(
            data["metadata"]
        )
    else:
        raise DeserializationError("VirtualServiceData.metadata required")
    if data.get("status") is not None:
        import capo_app_mesh.types.virtual_service_status

        out["status"] = capo_app_mesh.types.virtual_service_status._deserialize_json(
            data["status"]
        )
    else:
        raise DeserializationError("VirtualServiceData.status required")
    return out
