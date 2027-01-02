"""Generated from Smithy shape ``com.amazonaws.neptune#DeleteDBClusterSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string


class DeleteDBClusterSnapshotMessage(TypedDict, closed=True):
    db_cluster_snapshot_identifier: NotRequired["capo_neptune.types.string.String"]
    """<p>The identifier of the DB cluster snapshot to delete.</p> <p>Constraints: Must be the name of an existing DB cluster snapshot in the <code>available</code> state.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteDBClusterSnapshotMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_snapshot_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterSnapshotIdentifier",
                str(value["db_cluster_snapshot_identifier"]),
            )
        )
