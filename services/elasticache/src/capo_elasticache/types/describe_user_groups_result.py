"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeUserGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string
    import capo_elasticache.types.user_group_list


class DescribeUserGroupsResult(TypedDict, closed=True):
    user_groups: NotRequired["capo_elasticache.types.user_group_list.UserGroupList"]
    """<p>Returns a list of user groups.</p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords.></p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeUserGroupsResult:
    out: DescribeUserGroupsResult = {}  # type: ignore[typeddict-item]
    child_user_groups = el.find("UserGroups")
    if child_user_groups is not None:
        import capo_elasticache.types.user_group_list

        out["user_groups"] = capo_elasticache.types.user_group_list._deserialize_query(
            child_user_groups
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
