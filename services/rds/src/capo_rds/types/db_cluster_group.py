"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_member_list
    import capo_rds.types.db_cluster_group_pending_modified_values
    import capo_rds.types.db_cluster_group_status
    import capo_rds.types.integer_optional
    import capo_rds.types.routing_endpoint_configuration_info
    import capo_rds.types.string
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list


class DBClusterGroup(TypedDict, closed=True):
    db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The identifier of the DB cluster group.</p>"""
    db_cluster_group_resource_id: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Web Services Region-unique, immutable identifier for the DB cluster group.</p>"""
    db_cluster_group_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the DB cluster group.</p>"""
    status: NotRequired["capo_rds.types.db_cluster_group_status.DBClusterGroupStatus"]
    """<p>The status of the DB cluster group.</p> <p>Valid Values:</p> <ul> <li> <p> <code>creating</code> - Amazon RDS is creating the DB cluster group.</p> </li> <li> <p> <code>available</code> - The DB cluster group is ready to use.</p> </li> <li> <p> <code>modifying</code> - Amazon RDS is applying a change to the DB cluster group.</p> </li> <li> <p> <code>upgrading</code> - Amazon RDS is upgrading the DB cluster group.</p> </li> <li> <p> <code>deleting</code> - Amazon RDS is deleting the DB cluster group.</p> </li> <li> <p> <code>incompatible-restore</code> - Amazon RDS couldn't restore the DB cluster group.</p> </li> </ul>"""
    engine: NotRequired["capo_rds.types.string.String"]
    """<p>The database engine used by the DB cluster group.</p>"""
    min_engine_version: NotRequired["capo_rds.types.string.String"]
    """<p>The lowest engine version among the member DB clusters of the DB cluster group.</p>"""
    max_engine_version: NotRequired["capo_rds.types.string.String"]
    """<p>The highest engine version among the member DB clusters of the DB cluster group.</p>"""
    pending_modified_values: NotRequired[
        "capo_rds.types.db_cluster_group_pending_modified_values.DBClusterGroupPendingModifiedValues"
    ]
    """<p>Changes to the DB cluster group that are pending.</p>"""
    preferred_maintenance_window: NotRequired["capo_rds.types.string.String"]
    """<p>The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).</p>"""
    copy_tags_to_snapshot: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether tags are copied from the DB cluster group to snapshots of the DB cluster group.</p>"""
    preferred_backup_window: NotRequired["capo_rds.types.string.String"]
    """<p>The daily time range during which automated backups are created, in Universal Coordinated Time (UTC).</p>"""
    backup_retention_period: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which automated backups of the DB cluster group are retained.</p>"""
    earliest_restorable_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The earliest time to which the DB cluster group can be restored with point-in-time restore.</p>"""
    latest_restorable_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The latest time to which the DB cluster group can be restored with point-in-time restore.</p>"""
    db_cluster_group_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the DB cluster group was created, in Universal Coordinated Time (UTC).</p>"""
    deletion_protection: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled.</p>"""
    routing_enabled: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether routing is enabled for the DB cluster group.</p>"""
    routing_endpoint_configuration_info: NotRequired[
        "capo_rds.types.routing_endpoint_configuration_info.RoutingEndpointConfigurationInfo"
    ]
    """<p>The details of the routing endpoint of the DB cluster group. This element is returned only when routing is enabled.</p>"""
    tag_list: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>The tags assigned to the DB cluster group.</p>"""
    db_cluster_group_members: NotRequired[
        "capo_rds.types.db_cluster_group_member_list.DBClusterGroupMemberList"
    ]
    """<p>The DB clusters that are members of the DB cluster group.</p>"""
    admin_username: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the admin user that the routing endpoint uses to connect to the member DB clusters.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroup:
    out: DBClusterGroup = {}  # type: ignore[typeddict-item]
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
    child_db_cluster_group_arn = el.find("DBClusterGroupArn")
    if child_db_cluster_group_arn is not None:
        out["db_cluster_group_arn"] = str(child_db_cluster_group_arn.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.db_cluster_group_status

        out["status"] = capo_rds.types.db_cluster_group_status._deserialize_query(
            child_status
        )
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    child_min_engine_version = el.find("MinEngineVersion")
    if child_min_engine_version is not None:
        out["min_engine_version"] = str(child_min_engine_version.text or "")
    child_max_engine_version = el.find("MaxEngineVersion")
    if child_max_engine_version is not None:
        out["max_engine_version"] = str(child_max_engine_version.text or "")
    child_pending_modified_values = el.find("PendingModifiedValues")
    if child_pending_modified_values is not None:
        import capo_rds.types.db_cluster_group_pending_modified_values

        out["pending_modified_values"] = (
            capo_rds.types.db_cluster_group_pending_modified_values._deserialize_query(
                child_pending_modified_values
            )
        )
    child_preferred_maintenance_window = el.find("PreferredMaintenanceWindow")
    if child_preferred_maintenance_window is not None:
        out["preferred_maintenance_window"] = str(
            child_preferred_maintenance_window.text or ""
        )
    child_copy_tags_to_snapshot = el.find("CopyTagsToSnapshot")
    if child_copy_tags_to_snapshot is not None:
        out["copy_tags_to_snapshot"] = (
            child_copy_tags_to_snapshot.text or ""
        ).lower() == "true"
    child_preferred_backup_window = el.find("PreferredBackupWindow")
    if child_preferred_backup_window is not None:
        out["preferred_backup_window"] = str(child_preferred_backup_window.text or "")
    child_backup_retention_period = el.find("BackupRetentionPeriod")
    if child_backup_retention_period is not None:
        out["backup_retention_period"] = int(child_backup_retention_period.text or "")
    child_earliest_restorable_time = el.find("EarliestRestorableTime")
    if child_earliest_restorable_time is not None:
        import capo_rds.types.t_stamp

        out["earliest_restorable_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_earliest_restorable_time
        )
    child_latest_restorable_time = el.find("LatestRestorableTime")
    if child_latest_restorable_time is not None:
        import capo_rds.types.t_stamp

        out["latest_restorable_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_latest_restorable_time
        )
    child_db_cluster_group_create_time = el.find("DBClusterGroupCreateTime")
    if child_db_cluster_group_create_time is not None:
        import capo_rds.types.t_stamp

        out["db_cluster_group_create_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_db_cluster_group_create_time
        )
    child_deletion_protection = el.find("DeletionProtection")
    if child_deletion_protection is not None:
        out["deletion_protection"] = (
            child_deletion_protection.text or ""
        ).lower() == "true"
    child_routing_enabled = el.find("RoutingEnabled")
    if child_routing_enabled is not None:
        out["routing_enabled"] = (child_routing_enabled.text or "").lower() == "true"
    child_routing_endpoint_configuration_info = el.find(
        "RoutingEndpointConfigurationInfo"
    )
    if child_routing_endpoint_configuration_info is not None:
        import capo_rds.types.routing_endpoint_configuration_info

        out["routing_endpoint_configuration_info"] = (
            capo_rds.types.routing_endpoint_configuration_info._deserialize_query(
                child_routing_endpoint_configuration_info
            )
        )
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_rds.types.tag_list

        out["tag_list"] = capo_rds.types.tag_list._deserialize_query(child_tag_list)
    child_db_cluster_group_members = el.find("DBClusterGroupMembers")
    if child_db_cluster_group_members is not None:
        import capo_rds.types.db_cluster_group_member_list

        out["db_cluster_group_members"] = (
            capo_rds.types.db_cluster_group_member_list._deserialize_query(
                child_db_cluster_group_members
            )
        )
    child_admin_username = el.find("AdminUsername")
    if child_admin_username is not None:
        out["admin_username"] = str(child_admin_username.text or "")
    return out
