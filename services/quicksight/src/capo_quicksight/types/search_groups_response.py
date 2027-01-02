"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.group_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class SearchGroupsResponse(TypedDict, closed=True):
    group_list: NotRequired["capo_quicksight.types.group_list.GroupList"]
    """<p>A list of groups in a specified namespace that match the filters you set in your <code>SearchGroups</code> request.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>A pagination token that can be used in a subsequent request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchGroupsResponse:
    out: SearchGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("GroupList") is not None:
        import capo_quicksight.types.group_list

        out["group_list"] = capo_quicksight.types.group_list._deserialize_json(
            data["GroupList"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
