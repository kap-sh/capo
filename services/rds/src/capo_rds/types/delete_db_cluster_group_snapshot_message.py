"""Generated from Smithy shape ``com.amazonaws.rds#DeleteDBClusterGroupSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot_identifier


class DeleteDBClusterGroupSnapshotMessage(TypedDict, closed=True):
    db_cluster_group_snapshot_identifier: "capo_rds.types.db_cluster_group_snapshot_identifier.DBClusterGroupSnapshotIdentifier"
    """<p>The identifier of the DB cluster group snapshot to delete.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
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


def deserialize_query(el: Element) -> DeleteDBClusterGroupSnapshotMessage:
    out: DeleteDBClusterGroupSnapshotMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_snapshot_identifier = el.find(
        "DBClusterGroupSnapshotIdentifier"
    )
    if child_db_cluster_group_snapshot_identifier is not None:
        out["db_cluster_group_snapshot_identifier"] = str(
            child_db_cluster_group_snapshot_identifier.text or ""
        )
    else:
        out["db_cluster_group_snapshot_identifier"] = ""
    return out
