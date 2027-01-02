"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeSnapshotsListMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.snapshot_list
    import capo_elasticache.types.string


class DescribeSnapshotsListMessage(TypedDict, closed=True):
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    snapshots: NotRequired["capo_elasticache.types.snapshot_list.SnapshotList"]
    """<p>A list of snapshots. Each item in the list contains detailed information about one snapshot.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeSnapshotsListMessage:
    out: DescribeSnapshotsListMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_snapshots = el.find("Snapshots")
    if child_snapshots is not None:
        import capo_elasticache.types.snapshot_list

        out["snapshots"] = capo_elasticache.types.snapshot_list._deserialize_query(
            child_snapshots
        )
    return out
