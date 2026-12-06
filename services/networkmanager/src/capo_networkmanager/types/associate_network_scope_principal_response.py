"""Generated from Smithy shape ``com.amazonaws.networkmanager#AssociateNetworkScopePrincipalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_principal_state
    import capo_networkmanager.types.network_scope_principal_state_reason
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.principal


class AssociateNetworkScopePrincipalResponse(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope.</p>"""
    principal: "capo_networkmanager.types.principal.Principal"
    """<p>The principal.</p>"""
    principal_regions: (
        "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
    )
    """<p>The AWS Regions of the network scope. A principal always has all of the Regions of the network scope. To see whether the account is covered in each Region, call <code>ListNetworkScopePrincipals</code>.</p>"""
    state: "capo_networkmanager.types.network_scope_principal_state.NetworkScopePrincipalState"
    """<p>The state of the principal, which is <code>ASSOCIATING</code> while the association is being applied.</p>"""
    state_reason: NotRequired[
        "capo_networkmanager.types.network_scope_principal_state_reason.NetworkScopePrincipalStateReason"
    ]
    """<p>The reason for the current state of the principal, if a reason applies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateNetworkScopePrincipalResponse) -> dict:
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


def deserialize_json(data: dict) -> AssociateNetworkScopePrincipalResponse:
    out: AssociateNetworkScopePrincipalResponse = {}  # type: ignore[typeddict-item]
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
