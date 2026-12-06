"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupSnapshotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot_list
    import capo_rds.types.string


class DescribeDBClusterGroupSnapshotsResponse(TypedDict, closed=True):
    db_cluster_group_snapshots: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_list.DBClusterGroupSnapshotList"
    ]
    """<p>A list of DB cluster group snapshots.</p>"""
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>A pagination token that can be used in a later <code>DescribeDBClusterGroupSnapshots</code> request.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeDBClusterGroupSnapshotsResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_group_snapshots" in value:
        import capo_rds.types.db_cluster_group_snapshot_list

        capo_rds.types.db_cluster_group_snapshot_list.serialize_query(
            value["db_cluster_group_snapshots"],
            pairs,
            f"{key_prefix}DBClusterGroupSnapshots",
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(el: Element) -> DescribeDBClusterGroupSnapshotsResponse:
    out: DescribeDBClusterGroupSnapshotsResponse = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_snapshots = el.find("DBClusterGroupSnapshots")
    if child_db_cluster_group_snapshots is not None:
        import capo_rds.types.db_cluster_group_snapshot_list

        out["db_cluster_group_snapshots"] = (
            capo_rds.types.db_cluster_group_snapshot_list.deserialize_query(
                child_db_cluster_group_snapshots
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
