"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListNetworkScopesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_summary_list
    import capo_networkmanager.types.next_token


class ListNetworkScopesResponse(TypedDict, closed=True):
    network_scopes: (
        "capo_networkmanager.types.network_scope_summary_list.NetworkScopeSummaryList"
    )
    """<p>Information about the network scopes.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListNetworkScopesResponse) -> dict:
    out: dict = {}
    import capo_networkmanager.types.network_scope_summary_list

    out["NetworkScopes"] = (
        capo_networkmanager.types.network_scope_summary_list.serialize_json(
            value["network_scopes"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListNetworkScopesResponse:
    out: ListNetworkScopesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopes") is not None:
        import capo_networkmanager.types.network_scope_summary_list

        out["network_scopes"] = (
            capo_networkmanager.types.network_scope_summary_list.deserialize_json(
                data["NetworkScopes"]
            )
        )
    else:
        out["network_scopes"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
