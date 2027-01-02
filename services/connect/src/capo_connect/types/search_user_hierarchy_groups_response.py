"""Generated from Smithy shape ``com.amazonaws.connect#SearchUserHierarchyGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.user_hierarchy_group_list


class SearchUserHierarchyGroupsResponse(TypedDict, closed=True):
    user_hierarchy_groups: NotRequired[
        "capo_connect.types.user_hierarchy_group_list.UserHierarchyGroupList"
    ]
    """<p>Information about the userHierarchyGroups.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of userHierarchyGroups which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchUserHierarchyGroupsResponse:
    out: SearchUserHierarchyGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserHierarchyGroups") is not None:
        import capo_connect.types.user_hierarchy_group_list

        out["user_hierarchy_groups"] = (
            capo_connect.types.user_hierarchy_group_list._deserialize_json(
                data["UserHierarchyGroups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
