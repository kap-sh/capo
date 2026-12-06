"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterSnapshotDataGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_snapshot_data_group

DBClusterSnapshotDataGroupsList: TypeAlias = list[
    "capo_rds.types.db_cluster_snapshot_data_group.DBClusterSnapshotDataGroup"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterSnapshotDataGroupsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_snapshot_data_group

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_snapshot_data_group.serialize_query(
            item, pairs, f"{prefix}.DBClusterSnapshotDataGroup.{n}"
        )


def deserialize_query(el: Element) -> DBClusterSnapshotDataGroupsList:
    import capo_rds.types.db_cluster_snapshot_data_group

    out: DBClusterSnapshotDataGroupsList = []
    for child in el.findall("DBClusterSnapshotDataGroup"):
        out.append(
            capo_rds.types.db_cluster_snapshot_data_group.deserialize_query(child)
        )
    return out


def serialize_query_flat(
    value: DBClusterSnapshotDataGroupsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_snapshot_data_group

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_snapshot_data_group.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterSnapshotDataGroupsList:
    import capo_rds.types.db_cluster_snapshot_data_group

    out: DBClusterSnapshotDataGroupsList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_snapshot_data_group.deserialize_query(child)
        )
    return out
