"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupAutomatedBackupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup_list
    import capo_rds.types.db_cluster_group_marker


class DescribeDBClusterGroupAutomatedBackupsResponse(TypedDict, closed=True):
    db_cluster_group_automated_backups: NotRequired[
        "capo_rds.types.db_cluster_group_automated_backup_list.DBClusterGroupAutomatedBackupList"
    ]
    """<p>A list of automated backups of DB cluster groups.</p>"""
    marker: NotRequired["capo_rds.types.db_cluster_group_marker.DBClusterGroupMarker"]
    """<p>A pagination token that can be used in a later <code>DescribeDBClusterGroupAutomatedBackups</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDBClusterGroupAutomatedBackupsResponse:
    out: DescribeDBClusterGroupAutomatedBackupsResponse = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_automated_backups = el.find("DBClusterGroupAutomatedBackups")
    if child_db_cluster_group_automated_backups is not None:
        import capo_rds.types.db_cluster_group_automated_backup_list

        out["db_cluster_group_automated_backups"] = (
            capo_rds.types.db_cluster_group_automated_backup_list._deserialize_query(
                child_db_cluster_group_automated_backups
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
