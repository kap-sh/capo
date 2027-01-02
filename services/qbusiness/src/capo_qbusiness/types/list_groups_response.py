"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.group_summary_list
    import capo_qbusiness.types.next_token


class ListGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token that you can use in the subsequent request to retrieve the next set of groups that are mapped to users.</p>"""
    items: NotRequired["capo_qbusiness.types.group_summary_list.GroupSummaryList"]
    """<p>Summary information for list of groups that are mapped to users.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGroupsResponse:
    out: ListGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_qbusiness.types.group_summary_list

        out["items"] = capo_qbusiness.types.group_summary_list._deserialize_json(
            data["items"]
        )
    return out
