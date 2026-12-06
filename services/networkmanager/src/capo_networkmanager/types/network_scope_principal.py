"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopePrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_principal_state
    import capo_networkmanager.types.network_scope_principal_state_reason
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.principal


class NetworkScopePrincipal(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope.</p>"""
    principal: "capo_networkmanager.types.principal.Principal"
    """<p>The principal.</p>"""
    principal_regions: (
        "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
    )
    """<p>The AWS Regions of the network scope. A principal always has all of the Regions of the network scope. If the account isn't covered in a Region for a reason that you must fix, <code>StateReason</code> says so.</p>"""
    state: "capo_networkmanager.types.network_scope_principal_state.NetworkScopePrincipalState"
    """<p>The state of the principal. The possible values are the following:</p> <ul> <li> <p> <code>ASSOCIATING</code>: The principal is being associated with the network scope.</p> </li> <li> <p> <code>ASSOCIATED</code>: The principal is associated with the network scope.</p> </li> <li> <p> <code>FAILED</code>: The principal isn't covered in any Region of the network scope. If you must fix the cause, <code>StateReason</code> describes it. The association is retried, and the principal becomes <code>ASSOCIATED</code> when it's covered in at least one Region.</p> </li> <li> <p> <code>DISASSOCIATING</code>: The principal is being disassociated from the network scope.</p> </li> <li> <p> <code>DISASSOCIATED</code>: The principal is disassociated from the network scope. The network scope then removes the principal, so <code>ListNetworkScopePrincipals</code> no longer returns it.</p> </li> <li> <p> <code>INACTIVE</code>: The principal no longer qualifies for the network scope, because the account left the organization or the network scope's owner lost its standing in the organization. The network scope keeps the principal but doesn't cover it, and <code>StateReason</code> describes the cause. The principal returns to <code>ASSOCIATING</code> when the cause is resolved. This state applies only to network scopes with the <code>ORGANIZATIONS</code> access mode.</p> </li> </ul>"""
    state_reason: NotRequired[
        "capo_networkmanager.types.network_scope_principal_state_reason.NetworkScopePrincipalStateReason"
    ]
    """<p>The reason for the current state of the principal. A reason is always returned for a principal in the <code>INACTIVE</code> state. For a principal in the <code>FAILED</code> state, or in the <code>ASSOCIATED</code> state when it covers only some of the Regions of the network scope, a reason is returned when the cause is one that you must fix. A reason is also returned for a principal in the <code>DISASSOCIATING</code> state when you must complete a prerequisite to finish removing it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScopePrincipal) -> dict:
    out: dict = {}
    out["NetworkScopeId"] = value["network_scope_id"]
    out["Principal"] = value["principal"]
    import capo_networkmanager.types.network_scope_region_list

    out["PrincipalRegions"] = (
        capo_networkmanager.types.network_scope_region_list.serialize_json(
            value["principal_regions"]
        )
    )
    import capo_networkmanager.types.network_scope_principal_state

    out["State"] = (
        capo_networkmanager.types.network_scope_principal_state.serialize_json(
            value["state"]
        )
    )
    if "state_reason" in value:
        import capo_networkmanager.types.network_scope_principal_state_reason

        out["StateReason"] = (
            capo_networkmanager.types.network_scope_principal_state_reason.serialize_json(
                value["state_reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> NetworkScopePrincipal:
    out: NetworkScopePrincipal = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Principal") is not None:
        out["principal"] = data["Principal"]
    else:
        out["principal"] = ""
    if data.get("PrincipalRegions") is not None:
        import capo_networkmanager.types.network_scope_region_list

        out["principal_regions"] = (
            capo_networkmanager.types.network_scope_region_list.deserialize_json(
                data["PrincipalRegions"]
            )
        )
    else:
        out["principal_regions"] = []
    if data.get("State") is not None:
        import capo_networkmanager.types.network_scope_principal_state

        out["state"] = (
            capo_networkmanager.types.network_scope_principal_state.deserialize_json(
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
            capo_networkmanager.types.network_scope_principal_state_reason.deserialize_json(
                data["StateReason"]
            )
        )
    return out
