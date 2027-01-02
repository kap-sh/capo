"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterAutomatedBackupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_automated_backup_list
    import capo_rds.types.string


class DBClusterAutomatedBackupMessage(TypedDict, closed=True):
    marker: NotRequired["capo_rds.types.string.String"]
    """<p>The pagination token provided in the previous request. If this parameter is specified the response includes only records beyond the marker, up to <code>MaxRecords</code>.</p>"""
    db_cluster_automated_backups: NotRequired[
        "capo_rds.types.db_cluster_automated_backup_list.DBClusterAutomatedBackupList"
    ]
    """<p>A list of <code>DBClusterAutomatedBackup</code> backups.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterAutomatedBackupMessage:
    out: DBClusterAutomatedBackupMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_db_cluster_automated_backups = el.find("DBClusterAutomatedBackups")
    if child_db_cluster_automated_backups is not None:
        import capo_rds.types.db_cluster_automated_backup_list

        out["db_cluster_automated_backups"] = (
            capo_rds.types.db_cluster_automated_backup_list._deserialize_query(
                child_db_cluster_automated_backups
            )
        )
    return out
