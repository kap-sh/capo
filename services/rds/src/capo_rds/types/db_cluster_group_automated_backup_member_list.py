"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup_member

DBClusterGroupAutomatedBackupMemberList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_automated_backup_member.DBClusterGroupAutomatedBackupMember"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupAutomatedBackupMemberList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_rds.types.db_cluster_group_automated_backup_member

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_automated_backup_member.serialize_query(
            item, pairs, f"{prefix}.DBClusterGroupAutomatedBackupMember.{n}"
        )


def deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupMemberList:
    import capo_rds.types.db_cluster_group_automated_backup_member

    out: DBClusterGroupAutomatedBackupMemberList = []
    for child in el.findall("DBClusterGroupAutomatedBackupMember"):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup_member.deserialize_query(
                child
            )
        )
    return out


def serialize_query_flat(
    value: DBClusterGroupAutomatedBackupMemberList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_rds.types.db_cluster_group_automated_backup_member

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group_automated_backup_member.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterGroupAutomatedBackupMemberList:
    import capo_rds.types.db_cluster_group_automated_backup_member

    out: DBClusterGroupAutomatedBackupMemberList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup_member.deserialize_query(
                child
            )
        )
    return out
