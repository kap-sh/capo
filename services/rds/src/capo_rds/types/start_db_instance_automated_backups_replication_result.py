"""Generated from Smithy shape ``com.amazonaws.rds#StartDBInstanceAutomatedBackupsReplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_instance_automated_backup


class StartDBInstanceAutomatedBackupsReplicationResult(TypedDict, closed=True):
    db_instance_automated_backup: NotRequired[
        "capo_rds.types.db_instance_automated_backup.DBInstanceAutomatedBackup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StartDBInstanceAutomatedBackupsReplicationResult:
    out: StartDBInstanceAutomatedBackupsReplicationResult = {}  # type: ignore[typeddict-item]
    child_db_instance_automated_backup = el.find("DBInstanceAutomatedBackup")
    if child_db_instance_automated_backup is not None:
        import capo_rds.types.db_instance_automated_backup

        out["db_instance_automated_backup"] = (
            capo_rds.types.db_instance_automated_backup._deserialize_query(
                child_db_instance_automated_backup
            )
        )
    return out
