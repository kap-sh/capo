"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup_member

DBClusterGroupAutomatedBackupMemberList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_automated_backup_member.DBClusterGroupAutomatedBackupMember"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupMemberList:
    import capo_rds.types.db_cluster_group_automated_backup_member

    out: DBClusterGroupAutomatedBackupMemberList = []
    for child in el.findall("DBClusterGroupAutomatedBackupMember"):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup_member._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterGroupAutomatedBackupMemberList:
    import capo_rds.types.db_cluster_group_automated_backup_member

    out: DBClusterGroupAutomatedBackupMemberList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup_member._deserialize_query(
                child
            )
        )
    return out
