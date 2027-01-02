"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateNetworkScopePrincipalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_principal_state
    import capo_networkmanager.types.network_scope_principal_state_reason
    import capo_networkmanager.types.principal


class DisassociateNetworkScopePrincipalResponse(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope.</p>"""
    principal: "capo_networkmanager.types.principal.Principal"
    """<p>The principal.</p>"""
    state: "capo_networkmanager.types.network_scope_principal_state.NetworkScopePrincipalState"
    """<p>The state of the principal, which is <code>DISASSOCIATING</code> while the principal is being removed.</p>"""
    state_reason: NotRequired[
        "capo_networkmanager.types.network_scope_principal_state_reason.NetworkScopePrincipalStateReason"
    ]
    """<p>The reason for the current state of the principal, if a reason applies. A reason is included only when the removal has already started and is blocked by a prerequisite that you must complete.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateNetworkScopePrincipalResponse:
    out: DisassociateNetworkScopePrincipalResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    else:
        out["principal"] = ""
    if data.get("State") is not None:
        import capo_networkmanager.types.network_scope_principal_state

        out["state"] = (
            capo_networkmanager.types.network_scope_principal_state._deserialize_json(
                data["State"]
            )
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_networkmanager.types.network_scope_principal_state.NetworkScopePrincipalState",
            "",
        )
    if data.get("StateReason") is not None:
        import capo_networkmanager.types.network_scope_principal_state_reason

        out["state_reason"] = (
            capo_networkmanager.types.network_scope_principal_state_reason._deserialize_json(
                data["StateReason"]
            )
        )
    return out
