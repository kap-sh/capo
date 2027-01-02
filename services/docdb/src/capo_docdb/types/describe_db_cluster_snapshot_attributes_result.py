"""Generated from Smithy shape ``com.amazonaws.docdb#DescribeDBClusterSnapshotAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.db_cluster_snapshot_attributes_result


class DescribeDBClusterSnapshotAttributesResult(TypedDict, closed=True):
    db_cluster_snapshot_attributes_result: NotRequired[
        "capo_docdb.types.db_cluster_snapshot_attributes_result.DBClusterSnapshotAttributesResult"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDBClusterSnapshotAttributesResult:
    out: DescribeDBClusterSnapshotAttributesResult = {}  # type: ignore[typeddict-item]
    child_db_cluster_snapshot_attributes_result = el.find(
        "DBClusterSnapshotAttributesResult"
    )
    if child_db_cluster_snapshot_attributes_result is not None:
        import capo_docdb.types.db_cluster_snapshot_attributes_result

        out["db_cluster_snapshot_attributes_result"] = (
            capo_docdb.types.db_cluster_snapshot_attributes_result._deserialize_query(
                child_db_cluster_snapshot_attributes_result
            )
        )
    return out
