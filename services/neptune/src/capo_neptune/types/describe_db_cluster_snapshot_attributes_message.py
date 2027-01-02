"""Generated from Smithy shape ``com.amazonaws.neptune#DescribeDBClusterSnapshotAttributesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class DescribeDBClusterSnapshotAttributesMessage(TypedDict, closed=True):
    db_cluster_snapshot_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The identifier for the DB cluster snapshot to describe the attributes for.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDBClusterSnapshotAttributesMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_snapshot_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterSnapshotIdentifier",
                str(value["db_cluster_snapshot_identifier"]),
            )
        )
