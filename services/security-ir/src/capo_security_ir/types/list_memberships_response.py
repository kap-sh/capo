"""Generated from Smithy shape ``com.amazonaws.securityir#ListMembershipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.list_membership_items


class ListMembershipsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>An optional string that, if supplied on subsequent calls to ListMemberships, allows the API to fetch the next page of results. </p>"""
    items: NotRequired[
        "capo_security_ir.types.list_membership_items.ListMembershipItems"
    ]
    """<p>Request element for ListMemberships including the accountID, membershipARN, membershipID, membershipStatus, and region for each response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMembershipsResponse:
    out: ListMembershipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_security_ir.types.list_membership_items

        out["items"] = capo_security_ir.types.list_membership_items._deserialize_json(
            data["items"]
        )
    return out
