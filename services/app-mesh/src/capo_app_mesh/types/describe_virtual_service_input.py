"""Generated from Smithy shape ``com.amazonaws.appmesh#DescribeVirtualServiceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.account_id
    import capo_app_mesh.types.resource_name
    import capo_app_mesh.types.service_name


class DescribeVirtualServiceInput(TypedDict, closed=True):
    virtual_service_name: "capo_app_mesh.types.service_name.ServiceName"
    """<p>The name of the virtual service to describe.</p>"""
    mesh_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the service mesh that the virtual service resides in.</p>"""
    mesh_owner: NotRequired["capo_app_mesh.types.account_id.AccountId"]
    """<p>The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see <a href="https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html">Working with shared meshes</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeVirtualServiceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeVirtualServiceInput:
    out: DescribeVirtualServiceInput = {}  # type: ignore[typeddict-item]
    if data.get("virtualServiceName") is not None:
        out["virtual_service_name"] = data["virtualServiceName"]
    else:
        out["virtual_service_name"] = ""
    if data.get("meshName") is not None:
        out["mesh_name"] = data["meshName"]
    else:
        out["mesh_name"] = ""
    if data.get("meshOwner") is not None:
        out["mesh_owner"] = data["meshOwner"]
    return out
