"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBClusterGroupAutomatedBackupMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_automated_backup_member_list
    import capo_rds.types.db_cluster_group_marker


class DescribeDBClusterGroupAutomatedBackupMembersResponse(TypedDict, closed=True):
    db_cluster_group_automated_backup_members: NotRequired[
        "capo_rds.types.db_cluster_group_automated_backup_member_list.DBClusterGroupAutomatedBackupMemberList"
    ]
    """<p>A list of the DB clusters that are covered by the automated backups of the DB cluster group.</p>"""
    marker: NotRequired["capo_rds.types.db_cluster_group_marker.DBClusterGroupMarker"]
    """<p>A pagination token that can be used in a later <code>DescribeDBClusterGroupAutomatedBackupMembers</code> request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(
    el: Element,
) -> DescribeDBClusterGroupAutomatedBackupMembersResponse:
    out: DescribeDBClusterGroupAutomatedBackupMembersResponse = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_automated_backup_members = el.find(
        "DBClusterGroupAutomatedBackupMembers"
    )
    if child_db_cluster_group_automated_backup_members is not None:
        import capo_rds.types.db_cluster_group_automated_backup_member_list

        out["db_cluster_group_automated_backup_members"] = (
            capo_rds.types.db_cluster_group_automated_backup_member_list._deserialize_query(
                child_db_cluster_group_automated_backup_members
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
