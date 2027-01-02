"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterSnapshotDataGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_snapshot_data_groups_list
    import capo_rds.types.marker


class DescribeDBClusterSnapshotDataGroupsResponse(TypedDict, closed=True):
    db_cluster_snapshot_data_groups: NotRequired[
        "capo_rds.types.db_cluster_snapshot_data_groups_list.DBClusterSnapshotDataGroupsList"
    ]
    """<p>A list of the data groups in DB cluster snapshots.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>A pagination token that can be used in a later <code>DescribeDBClusterSnapshotDataGroups</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDBClusterSnapshotDataGroupsResponse:
    out: DescribeDBClusterSnapshotDataGroupsResponse = {}  # type: ignore[typeddict-item]
    child_db_cluster_snapshot_data_groups = el.find("DBClusterSnapshotDataGroups")
    if child_db_cluster_snapshot_data_groups is not None:
        import capo_rds.types.db_cluster_snapshot_data_groups_list

        out["db_cluster_snapshot_data_groups"] = (
            capo_rds.types.db_cluster_snapshot_data_groups_list._deserialize_query(
                child_db_cluster_snapshot_data_groups
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
