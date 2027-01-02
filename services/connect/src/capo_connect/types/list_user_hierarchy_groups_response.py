"""Generated from Smithy shape ``com.amazonaws.connect#ListUserHierarchyGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group_summary_list
    import capo_connect.types.next_token


class ListUserHierarchyGroupsResponse(TypedDict, closed=True):
    user_hierarchy_group_summary_list: NotRequired[
        "capo_connect.types.hierarchy_group_summary_list.HierarchyGroupSummaryList"
    ]
    """<p>Information about the hierarchy groups.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUserHierarchyGroupsResponse:
    out: ListUserHierarchyGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserHierarchyGroupSummaryList") is not None:
        import capo_connect.types.hierarchy_group_summary_list

        out["user_hierarchy_group_summary_list"] = (
            capo_connect.types.hierarchy_group_summary_list._deserialize_json(
                data["UserHierarchyGroupSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
