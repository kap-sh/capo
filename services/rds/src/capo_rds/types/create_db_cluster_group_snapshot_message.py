"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBClusterGroupSnapshotMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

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
def serialize_query(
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

        capo_rds.types.tag_list.serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )


def deserialize_query(el: Element) -> CreateDBClusterGroupSnapshotMessage:
    out: CreateDBClusterGroupSnapshotMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    else:
        out["db_cluster_group_identifier"] = ""
    child_db_cluster_group_snapshot_identifier = el.find(
        "DBClusterGroupSnapshotIdentifier"
    )
    if child_db_cluster_group_snapshot_identifier is not None:
        out["db_cluster_group_snapshot_identifier"] = str(
            child_db_cluster_group_snapshot_identifier.text or ""
        )
    else:
        out["db_cluster_group_snapshot_identifier"] = ""
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_rds.types.tag_list

        out["tags"] = capo_rds.types.tag_list.deserialize_query(child_tags)
    return out
