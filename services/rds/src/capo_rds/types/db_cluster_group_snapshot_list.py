"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot

DBClusterGroupSnapshotList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_snapshot.DBClusterGroupSnapshot"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupSnapshotList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_snapshot

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_snapshot.serialize_query(
            item, pairs, f"{prefix}.DBClusterGroupSnapshot.{n}"
        )


def deserialize_query(el: Element) -> DBClusterGroupSnapshotList:
    import capo_rds.types.db_cluster_group_snapshot

    out: DBClusterGroupSnapshotList = []
    for child in el.findall("DBClusterGroupSnapshot"):
        out.append(capo_rds.types.db_cluster_group_snapshot.deserialize_query(child))
    return out


def serialize_query_flat(
    value: DBClusterGroupSnapshotList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_snapshot

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_snapshot.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupSnapshotList:
    import capo_rds.types.db_cluster_group_snapshot

    out: DBClusterGroupSnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group_snapshot.deserialize_query(child))
    return out
