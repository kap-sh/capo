"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBClusterGroupSnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot


class CreateDBClusterGroupSnapshotResult(TypedDict, closed=True):
    db_cluster_group_snapshot: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot.DBClusterGroupSnapshot"
    ]
    """<p>The DB cluster group snapshot.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: CreateDBClusterGroupSnapshotResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_group_snapshot" in value:
        import capo_rds.types.db_cluster_group_snapshot

        capo_rds.types.db_cluster_group_snapshot.serialize_query(
            value["db_cluster_group_snapshot"],
            pairs,
            f"{key_prefix}DBClusterGroupSnapshot",
        )


def deserialize_query(el: Element) -> CreateDBClusterGroupSnapshotResult:
    out: CreateDBClusterGroupSnapshotResult = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_snapshot = el.find("DBClusterGroupSnapshot")
    if child_db_cluster_group_snapshot is not None:
        import capo_rds.types.db_cluster_group_snapshot

        out["db_cluster_group_snapshot"] = (
            capo_rds.types.db_cluster_group_snapshot.deserialize_query(
                child_db_cluster_group_snapshot
            )
        )
    return out
