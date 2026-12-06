"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListNetworkScopePrincipalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_principal_list
    import capo_networkmanager.types.next_token


class ListNetworkScopePrincipalsResponse(TypedDict, closed=True):
    network_scope_principals: "capo_networkmanager.types.network_scope_principal_list.NetworkScopePrincipalList"
    """<p>Information about the principals.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNetworkScopePrincipalsResponse) -> dict:
    out: dict = {}
    import capo_networkmanager.types.network_scope_principal_list

    out["NetworkScopePrincipals"] = (
        capo_networkmanager.types.network_scope_principal_list.serialize_json(
            value["network_scope_principals"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListNetworkScopePrincipalsResponse:
    out: ListNetworkScopePrincipalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopePrincipals") is not None:
        import capo_networkmanager.types.network_scope_principal_list

        out["network_scope_principals"] = (
            capo_networkmanager.types.network_scope_principal_list.deserialize_json(
                data["NetworkScopePrincipals"]
            )
        )
    else:
        out["network_scope_principals"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
