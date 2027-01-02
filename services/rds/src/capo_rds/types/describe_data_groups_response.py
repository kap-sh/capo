"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDataGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_list
    import capo_rds.types.marker


class DescribeDataGroupsResponse(TypedDict, closed=True):
    data_groups: NotRequired["capo_rds.types.data_group_list.DataGroupList"]
    """<p>A list of data groups.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>A pagination token that can be used in a later <code>DescribeDataGroups</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDataGroupsResponse:
    out: DescribeDataGroupsResponse = {}  # type: ignore[typeddict-item]
    child_data_groups = el.find("DataGroups")
    if child_data_groups is not None:
        import capo_rds.types.data_group_list

        out["data_groups"] = capo_rds.types.data_group_list._deserialize_query(
            child_data_groups
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
