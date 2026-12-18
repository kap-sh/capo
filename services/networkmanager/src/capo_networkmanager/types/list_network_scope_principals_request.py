"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListNetworkScopePrincipalsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.principal_list


class ListNetworkScopePrincipalsRequest(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope.</p>"""
    principals: NotRequired["capo_networkmanager.types.principal_list.PrincipalList"]
    """<p>The principals to return. Only principals that are associated with the network scope are returned, so a page can contain fewer than <code>MaxResults</code> principals and still include a <code>NextToken</code>. You can specify from 1 to 100 principals.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return. Valid values are from 1 to 500.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNetworkScopePrincipalsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListNetworkScopePrincipalsRequest:
    out: ListNetworkScopePrincipalsRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Principals") is not None:
        import capo_networkmanager.types.principal_list

        out["principals"] = capo_networkmanager.types.principal_list.deserialize_json(
            data["Principals"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
