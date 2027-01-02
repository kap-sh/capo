"""Generated from Smithy shape ``com.amazonaws.quicksight#ListRoleMembershipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.groups_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListRoleMembershipsResponse(TypedDict, closed=True):
    members_list: NotRequired["capo_quicksight.types.groups_list.GroupsList"]
    """<p>The list of groups associated with a role</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>A pagination token that can be used in a subsequent request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRoleMembershipsResponse:
    out: ListRoleMembershipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MembersList") is not None:
        import capo_quicksight.types.groups_list

        out["members_list"] = capo_quicksight.types.groups_list._deserialize_json(
            data["MembersList"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
