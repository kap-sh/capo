"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot_identifier


class DeleteDBClusterGroupSnapshotMessage(TypedDict, closed=True):
    db_cluster_group_snapshot_identifier: "capo_rds.types.db_cluster_group_snapshot_identifier.DBClusterGroupSnapshotIdentifier"
    """<p>The identifier of the DB cluster group snapshot to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBClusterGroupSnapshotMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupSnapshotIdentifier",
            str(value["db_cluster_group_snapshot_identifier"]),
        )
    )
