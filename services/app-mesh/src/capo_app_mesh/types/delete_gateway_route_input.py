"""Generated from Smithy shape ``com.amazonaws.appmesh#DeleteGatewayRouteInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.account_id
    import capo_app_mesh.types.resource_name


class DeleteGatewayRouteInput(TypedDict, closed=True):
    gateway_route_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the gateway route to delete.</p>"""
    mesh_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the service mesh to delete the gateway route from.</p>"""
    virtual_gateway_name: "capo_app_mesh.types.resource_name.ResourceName"
    """<p>The name of the virtual gateway to delete the route from.</p>"""
    mesh_owner: NotRequired["capo_app_mesh.types.account_id.AccountId"]
    """<p>The Amazon Web Services IAM account ID of the service mesh owner. If the account ID is not your own, then it's the ID of the account that shared the mesh with your account. For more information about mesh sharing, see <a href="https://docs.aws.amazon.com/app-mesh/latest/userguide/sharing.html">Working with shared meshes</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteGatewayRouteInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteGatewayRouteInput:
    out: DeleteGatewayRouteInput = {}  # type: ignore[typeddict-item]
    if data.get("gatewayRouteName") is not None:
        out["gateway_route_name"] = data["gatewayRouteName"]
    else:
        out["gateway_route_name"] = ""
    if data.get("meshName") is not None:
        out["mesh_name"] = data["meshName"]
    else:
        out["mesh_name"] = ""
    if data.get("virtualGatewayName") is not None:
        out["virtual_gateway_name"] = data["virtualGatewayName"]
    else:
        out["virtual_gateway_name"] = ""
    if data.get("meshOwner") is not None:
        out["mesh_owner"] = data["meshOwner"]
    return out
