"""Generated from Smithy shape ``com.amazonaws.rds#DBInstanceAutomatedBackupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_instance_automated_backup

DBInstanceAutomatedBackupList: TypeAlias = list[
    "capo_rds.types.db_instance_automated_backup.DBInstanceAutomatedBackup"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBInstanceAutomatedBackupList:
    import capo_rds.types.db_instance_automated_backup

    out: DBInstanceAutomatedBackupList = []
    for child in el.findall("DBInstanceAutomatedBackup"):
        out.append(capo_rds.types.db_instance_automated_backup.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DBInstanceAutomatedBackupList:
    import capo_rds.types.db_instance_automated_backup

    out: DBInstanceAutomatedBackupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_instance_automated_backup.deserialize_query(child))
    return out
