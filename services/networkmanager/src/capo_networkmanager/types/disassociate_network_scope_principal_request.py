"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateNetworkScopePrincipalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.principal


class DisassociateNetworkScopePrincipalRequest(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope to disassociate the principal from.</p>"""
    principal: "capo_networkmanager.types.principal.Principal"
    """<p>The principal to disassociate.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateNetworkScopePrincipalRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateNetworkScopePrincipalRequest:
    out: DisassociateNetworkScopePrincipalRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    else:
        out["principal"] = ""
    return out
