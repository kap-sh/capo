"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBClusterGroupSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_snapshot_identifier
    import capo_rds.types.tag_list


class CreateDBClusterGroupSnapshotMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier of the DB cluster group to create a snapshot of.</p>"""
    db_cluster_group_snapshot_identifier: "capo_rds.types.db_cluster_group_snapshot_identifier.DBClusterGroupSnapshotIdentifier"
    """<p>The identifier of the DB cluster group snapshot. This parameter is stored as a lowercase string.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the DB cluster group snapshot.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateDBClusterGroupSnapshotMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupIdentifier",
            str(value["db_cluster_group_identifier"]),
        )
    )
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupSnapshotIdentifier",
            str(value["db_cluster_group_snapshot_identifier"]),
        )
    )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
