"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupMemberSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_member_snapshot

DBClusterGroupMemberSnapshotList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_member_snapshot.DBClusterGroupMemberSnapshot"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupMemberSnapshotList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_member_snapshot

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_member_snapshot.serialize_query(
            item, pairs, f"{prefix}.DBClusterGroupMemberSnapshot.{n}"
        )


def deserialize_query(el: Element) -> DBClusterGroupMemberSnapshotList:
    import capo_rds.types.db_cluster_group_member_snapshot

    out: DBClusterGroupMemberSnapshotList = []
    for child in el.findall("DBClusterGroupMemberSnapshot"):
        out.append(
            capo_rds.types.db_cluster_group_member_snapshot.deserialize_query(child)
        )
    return out


def serialize_query_flat(
    value: DBClusterGroupMemberSnapshotList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_member_snapshot

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_member_snapshot.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterGroupMemberSnapshotList:
    import capo_rds.types.db_cluster_group_member_snapshot

    out: DBClusterGroupMemberSnapshotList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_group_member_snapshot.deserialize_query(child)
        )
    return out
