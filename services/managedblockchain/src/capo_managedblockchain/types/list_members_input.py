"""Generated from Smithy shape ``com.amazonaws.managedblockchain#ListMembersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.is_owned
    import capo_managedblockchain.types.member_list_max_results
    import capo_managedblockchain.types.member_status
    import capo_managedblockchain.types.pagination_token
    import capo_managedblockchain.types.resource_id_string
    import capo_managedblockchain.types.string


class ListMembersInput(TypedDict, closed=True):
    network_id: "capo_managedblockchain.types.resource_id_string.ResourceIdString"
    """<p>The unique identifier of the network for which to list members.</p>"""
    name: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The optional name of the member to list.</p>"""
    status: NotRequired["capo_managedblockchain.types.member_status.MemberStatus"]
    """<p>An optional status specifier. If provided, only members currently in this status are listed.</p>"""
    is_owned: NotRequired["capo_managedblockchain.types.is_owned.IsOwned"]
    """<p>An optional Boolean value. If provided, the request is limited either to members that the current Amazon Web Services account owns (<code>true</code>) or that other Amazon Web Services accountsn own (<code>false</code>). If omitted, all members are listed.</p>"""
    max_results: NotRequired[
        "capo_managedblockchain.types.member_list_max_results.MemberListMaxResults"
    ]
    """<p>The maximum number of members to return in the request.</p>"""
    next_token: NotRequired[
        "capo_managedblockchain.types.pagination_token.PaginationToken"
    ]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListMembersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMembersInput:
    out: ListMembersInput = {}  # type: ignore[typeddict-item]
    if data.get("NetworkId") is not None:
        out["network_id"] = data["NetworkId"]
    else:
        out["network_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_managedblockchain.types.member_status

        out["status"] = capo_managedblockchain.types.member_status.deserialize_json(
            data["Status"]
        )
    if data.get("IsOwned") is not None:
        out["is_owned"] = data["IsOwned"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
