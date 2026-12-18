"""Generated from Smithy shape ``com.amazonaws.networkmanager#AssociateNetworkScopePrincipalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.principal


class AssociateNetworkScopePrincipalRequest(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope to associate the principal with.</p>"""
    principal: "capo_networkmanager.types.principal.Principal"
    """<p>The 12-digit ID of the AWS account to associate with the network scope.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateNetworkScopePrincipalRequest) -> dict:
    out: dict = {}
    out["Principal"] = value["principal"]
    return out


def deserialize_json(data: dict) -> AssociateNetworkScopePrincipalRequest:
    out: AssociateNetworkScopePrincipalRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    else:
        out["principal"] = ""
    return out
