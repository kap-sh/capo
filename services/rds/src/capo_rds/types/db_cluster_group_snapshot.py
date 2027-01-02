"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.backup_window
    import capo_rds.types.db_cluster_group_engine
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_member_snapshot_list
    import capo_rds.types.db_cluster_group_resource_id
    import capo_rds.types.db_cluster_group_snapshot_arn
    import capo_rds.types.db_cluster_group_snapshot_identifier
    import capo_rds.types.db_cluster_group_snapshot_status
    import capo_rds.types.db_cluster_group_snapshot_type
    import capo_rds.types.integer_optional
    import capo_rds.types.string
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list


class DBClusterGroupSnapshot(TypedDict, closed=True):
    db_cluster_group_snapshot_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_identifier.DBClusterGroupSnapshotIdentifier"
    ]
    """<p>The identifier of the DB cluster group snapshot.</p>"""
    db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The identifier of the DB cluster group that the snapshot was created from.</p>"""
    db_cluster_group_resource_id: NotRequired[
        "capo_rds.types.db_cluster_group_resource_id.DBClusterGroupResourceId"
    ]
    """<p>The resource ID of the DB cluster group that the snapshot was created from.</p>"""
    db_cluster_group_snapshot_arn: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_arn.DBClusterGroupSnapshotArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the DB cluster group snapshot.</p>"""
    snapshot_type: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_type.DBClusterGroupSnapshotType"
    ]
    """<p>The type of the DB cluster group snapshot.</p> <p>Valid Values:</p> <ul> <li> <p> <code>manual</code> - You created the snapshot.</p> </li> <li> <p> <code>automated</code> - Amazon RDS created the snapshot as an automated backup.</p> </li> <li> <p> <code>awsbackup</code> - Amazon Web Services Backup created the snapshot.</p> </li> </ul>"""
    snapshot_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the snapshot was taken, in Universal Coordinated Time (UTC).</p>"""
    engine: NotRequired["capo_rds.types.db_cluster_group_engine.DBClusterGroupEngine"]
    """<p>The database engine of the DB cluster group that the snapshot was created from.</p>"""
    status: NotRequired[
        "capo_rds.types.db_cluster_group_snapshot_status.DBClusterGroupSnapshotStatus"
    ]
    """<p>The status of the DB cluster group snapshot.</p> <p>Valid Values:</p> <ul> <li> <p> <code>creating</code> - Amazon RDS is creating the snapshot.</p> </li> <li> <p> <code>available</code> - The snapshot is ready to use.</p> </li> <li> <p> <code>deleting</code> - Amazon RDS is deleting the snapshot.</p> </li> <li> <p> <code>failed</code> - Amazon RDS couldn't create the snapshot.</p> </li> </ul>"""
    snapshot_database_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The point in time that the data in the snapshot reflects, in Universal Coordinated Time (UTC).</p>"""
    db_cluster_group_member_snapshots: NotRequired[
        "capo_rds.types.db_cluster_group_member_snapshot_list.DBClusterGroupMemberSnapshotList"
    ]
    """<p>The snapshots of the member DB clusters.</p>"""
    backup_retention_period: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The backup retention period of the DB cluster group when the snapshot was taken.</p>"""
    preferred_backup_window: NotRequired["capo_rds.types.backup_window.BackupWindow"]
    """<p>The preferred backup window of the DB cluster group when the snapshot was taken.</p>"""
    admin_username: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the admin user of the DB cluster group when the snapshot was taken.</p>"""
    tag_list: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>The tags assigned to the DB cluster group snapshot.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupSnapshot:
    out: DBClusterGroupSnapshot = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_snapshot_identifier = el.find(
        "DBClusterGroupSnapshotIdentifier"
    )
    if child_db_cluster_group_snapshot_identifier is not None:
        out["db_cluster_group_snapshot_identifier"] = str(
            child_db_cluster_group_snapshot_identifier.text or ""
        )
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    child_db_cluster_group_resource_id = el.find("DBClusterGroupResourceId")
    if child_db_cluster_group_resource_id is not None:
        out["db_cluster_group_resource_id"] = str(
            child_db_cluster_group_resource_id.text or ""
        )
    child_db_cluster_group_snapshot_arn = el.find("DBClusterGroupSnapshotArn")
    if child_db_cluster_group_snapshot_arn is not None:
        out["db_cluster_group_snapshot_arn"] = str(
            child_db_cluster_group_snapshot_arn.text or ""
        )
    child_snapshot_type = el.find("SnapshotType")
    if child_snapshot_type is not None:
        import capo_rds.types.db_cluster_group_snapshot_type

        out["snapshot_type"] = (
            capo_rds.types.db_cluster_group_snapshot_type._deserialize_query(
                child_snapshot_type
            )
        )
    child_snapshot_create_time = el.find("SnapshotCreateTime")
    if child_snapshot_create_time is not None:
        import capo_rds.types.t_stamp

        out["snapshot_create_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_snapshot_create_time
        )
    child_engine = el.find("Engine")
    if child_engine is not None:
        import capo_rds.types.db_cluster_group_engine

        out["engine"] = capo_rds.types.db_cluster_group_engine._deserialize_query(
            child_engine
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.db_cluster_group_snapshot_status

        out["status"] = (
            capo_rds.types.db_cluster_group_snapshot_status._deserialize_query(
                child_status
            )
        )
    child_snapshot_database_time = el.find("SnapshotDatabaseTime")
    if child_snapshot_database_time is not None:
        import capo_rds.types.t_stamp

        out["snapshot_database_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_snapshot_database_time
        )
    child_db_cluster_group_member_snapshots = el.find("DBClusterGroupMemberSnapshots")
    if child_db_cluster_group_member_snapshots is not None:
        import capo_rds.types.db_cluster_group_member_snapshot_list

        out["db_cluster_group_member_snapshots"] = (
            capo_rds.types.db_cluster_group_member_snapshot_list._deserialize_query(
                child_db_cluster_group_member_snapshots
            )
        )
    child_backup_retention_period = el.find("BackupRetentionPeriod")
    if child_backup_retention_period is not None:
        out["backup_retention_period"] = int(child_backup_retention_period.text or "")
    child_preferred_backup_window = el.find("PreferredBackupWindow")
    if child_preferred_backup_window is not None:
        out["preferred_backup_window"] = str(child_preferred_backup_window.text or "")
    child_admin_username = el.find("AdminUsername")
    if child_admin_username is not None:
        out["admin_username"] = str(child_admin_username.text or "")
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_rds.types.tag_list

        out["tag_list"] = capo_rds.types.tag_list._deserialize_query(child_tag_list)
    return out
