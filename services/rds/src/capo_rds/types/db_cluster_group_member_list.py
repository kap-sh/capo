"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_member

DBClusterGroupMemberList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_member.DBClusterGroupMember"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupMemberList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_member

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_member.serialize_query(
            item, pairs, f"{prefix}.DBClusterGroupMember.{n}"
        )


def deserialize_query(el: Element) -> DBClusterGroupMemberList:
    import capo_rds.types.db_cluster_group_member

    out: DBClusterGroupMemberList = []
    for child in el.findall("DBClusterGroupMember"):
        out.append(capo_rds.types.db_cluster_group_member.deserialize_query(child))
    return out


def serialize_query_flat(
    value: DBClusterGroupMemberList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group_member

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_member.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupMemberList:
    import capo_rds.types.db_cluster_group_member

    out: DBClusterGroupMemberList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group_member.deserialize_query(child))
    return out
