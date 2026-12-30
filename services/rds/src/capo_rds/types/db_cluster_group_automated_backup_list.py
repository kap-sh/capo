"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup

DBClusterGroupAutomatedBackupList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_automated_backup.DBClusterGroupAutomatedBackup"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBClusterGroupAutomatedBackupList:
    import capo_rds.types.db_cluster_group_automated_backup

    out: DBClusterGroupAutomatedBackupList = []
    for child in el.findall("DBClusterGroupAutomatedBackup"):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup.deserialize_query(child)
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterGroupAutomatedBackupList:
    import capo_rds.types.db_cluster_group_automated_backup

    out: DBClusterGroupAutomatedBackupList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_group_automated_backup.deserialize_query(child)
        )
    return out
