"""Generated from Smithy shape ``com.amazonaws.rds#RestoreDBClusterGroupToPointInTimeMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.backup_window
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_resource_id
    import capo_rds.types.integer_optional
    import capo_rds.types.maintenance_window
    import capo_rds.types.member_cluster_override_list
    import capo_rds.types.member_cluster_provisioning_configuration
    import capo_rds.types.routing_endpoint_configuration
    import capo_rds.types.sensitive_string
    import capo_rds.types.string
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list
    import capo_rds.types.tag_specification_list


class RestoreDBClusterGroupToPointInTimeMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier for the new DB cluster group. This parameter is stored as a lowercase string.</p> <p>Constraints:</p> <ul> <li> <p>Must contain from 1 to 63 letters, numbers, or hyphens.</p> </li> <li> <p>First character must be a letter.</p> </li> <li> <p>Can't end with a hyphen or contain two consecutive hyphens.</p> </li> <li> <p>Must be unique for all DB cluster groups owned by your Amazon Web Services account in the current Amazon Web Services Region.</p> </li> </ul>"""
    member_cluster_provisioning_configuration: NotRequired[
        "capo_rds.types.member_cluster_provisioning_configuration.MemberClusterProvisioningConfiguration"
    ]
    """<p>The settings to use for every DB cluster that Amazon RDS creates in the restored DB cluster group. To use different settings for specific DB clusters, use <code>MemberClusterOverrides</code>.</p>"""
    member_cluster_overrides: NotRequired[
        "capo_rds.types.member_cluster_override_list.MemberClusterOverrideList"
    ]
    """<p>A list of per-DB cluster settings that override <code>MemberClusterProvisioningConfiguration</code> for specific source DB clusters.</p>"""
    preferred_maintenance_window: NotRequired[
        "capo_rds.types.maintenance_window.MaintenanceWindow"
    ]
    """<p>The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).</p> <p>Format: <code>ddd:hh24:mi-ddd:hh24:mi</code> </p> <p>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.</p> <p>Default: The preferred maintenance window of the source DB cluster group.</p> <p>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.</p> <p>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters.</p>"""
    copy_tags_to_snapshot: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them.</p>"""
    preferred_backup_window: NotRequired["capo_rds.types.backup_window.BackupWindow"]
    """<p>The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).</p> <p>Format: <code>hh24:mi-hh24:mi</code> </p> <p>Default: The preferred backup window of the source DB cluster group.</p> <p>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group.</p>"""
    backup_retention_period: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which automated backups of the restored DB cluster group are retained.</p> <p>Default: The backup retention period of the source DB cluster group.</p> <p>Constraints: Must be a value from 1 to 35. Can't be greater than the backup retention period of any member DB cluster.</p>"""
    deletion_protection: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled.</p>"""
    enable_routing: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to enable routing for the DB cluster group. When routing is enabled, Amazon RDS creates a routing endpoint that applications connect to instead of connecting to each member DB cluster.</p> <p>When you enable routing, you must specify <code>VpcSubnetIds</code> in <code>RoutingEndpointConfiguration</code>, and you must specify <code>AdminUsername</code> and <code>AdminUserPassword</code>.</p> <p>Default: <code>false</code>, even when routing is enabled on the source DB cluster group.</p>"""
    routing_endpoint_configuration: NotRequired[
        "capo_rds.types.routing_endpoint_configuration.RoutingEndpointConfiguration"
    ]
    """<p>The settings of the routing endpoint. Specify this parameter only when <code>EnableRouting</code> is <code>true</code>, and include <code>VpcSubnetIds</code>.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the restored DB cluster group.</p>"""
    tag_specifications: NotRequired[
        "capo_rds.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>Tags to assign to resources associated with the DB cluster group.</p>"""
    admin_username: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the admin user that the routing endpoint uses to connect to the member DB clusters.</p> <p>You can specify this parameter only when the source has no admin user. Otherwise, the restored DB cluster group uses the admin user of the source.</p>"""
    admin_user_password: NotRequired["capo_rds.types.sensitive_string.SensitiveString"]
    """<p>The password for the admin user. If you specify this parameter without <code>AdminUsername</code>, it changes the password of the admin user that the restored DB cluster group inherits from the source.</p>"""
    source_db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The identifier of the source DB cluster group. Specify either <code>SourceDBClusterGroupIdentifier</code> or <code>SourceDBClusterGroupResourceId</code>.</p>"""
    source_db_cluster_group_resource_id: NotRequired[
        "capo_rds.types.db_cluster_group_resource_id.DBClusterGroupResourceId"
    ]
    """<p>The resource ID of the source DB cluster group. Use the resource ID to restore from the retained automated backups of a deleted DB cluster group. Specify either <code>SourceDBClusterGroupIdentifier</code> or <code>SourceDBClusterGroupResourceId</code>.</p>"""
    restore_to_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The date and time to restore the DB cluster group to, in Universal Coordinated Time (UTC).</p> <p>Constraints: Must be within the restore window of the source DB cluster group. Can't be specified if <code>UseLatestRestorableTime</code> is enabled.</p>"""
    use_latest_restorable_time: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to restore the DB cluster group to the latest restorable backup time. Can't be specified if <code>RestoreToTime</code> is specified.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: RestoreDBClusterGroupToPointInTimeMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupIdentifier",
            str(value["db_cluster_group_identifier"]),
        )
    )
    if "member_cluster_provisioning_configuration" in value:
        import capo_rds.types.member_cluster_provisioning_configuration

        capo_rds.types.member_cluster_provisioning_configuration.serialize_query(
            value["member_cluster_provisioning_configuration"],
            pairs,
            f"{key_prefix}MemberClusterProvisioningConfiguration",
        )
    if "member_cluster_overrides" in value:
        import capo_rds.types.member_cluster_override_list

        capo_rds.types.member_cluster_override_list.serialize_query(
            value["member_cluster_overrides"],
            pairs,
            f"{key_prefix}MemberClusterOverrides",
        )
    if "preferred_maintenance_window" in value:
        pairs.append(
            (
                f"{key_prefix}PreferredMaintenanceWindow",
                str(value["preferred_maintenance_window"]),
            )
        )
    if "copy_tags_to_snapshot" in value:
        pairs.append(
            (
                f"{key_prefix}CopyTagsToSnapshot",
                "true" if value["copy_tags_to_snapshot"] else "false",
            )
        )
    if "preferred_backup_window" in value:
        pairs.append(
            (
                f"{key_prefix}PreferredBackupWindow",
                str(value["preferred_backup_window"]),
            )
        )
    if "backup_retention_period" in value:
        pairs.append(
            (
                f"{key_prefix}BackupRetentionPeriod",
                str(value["backup_retention_period"]),
            )
        )
    if "deletion_protection" in value:
        pairs.append(
            (
                f"{key_prefix}DeletionProtection",
                "true" if value["deletion_protection"] else "false",
            )
        )
    if "enable_routing" in value:
        pairs.append(
            (
                f"{key_prefix}EnableRouting",
                "true" if value["enable_routing"] else "false",
            )
        )
    if "routing_endpoint_configuration" in value:
        import capo_rds.types.routing_endpoint_configuration

        capo_rds.types.routing_endpoint_configuration.serialize_query(
            value["routing_endpoint_configuration"],
            pairs,
            f"{key_prefix}RoutingEndpointConfiguration",
        )
    if "tags" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list.serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "tag_specifications" in value:
        import capo_rds.types.tag_specification_list

        capo_rds.types.tag_specification_list.serialize_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecifications"
        )
    if "admin_username" in value:
        pairs.append((f"{key_prefix}AdminUsername", str(value["admin_username"])))
    if "admin_user_password" in value:
        pairs.append(
            (f"{key_prefix}AdminUserPassword", str(value["admin_user_password"]))
        )
    if "source_db_cluster_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}SourceDBClusterGroupIdentifier",
                str(value["source_db_cluster_group_identifier"]),
            )
        )
    if "source_db_cluster_group_resource_id" in value:
        pairs.append(
            (
                f"{key_prefix}SourceDBClusterGroupResourceId",
                str(value["source_db_cluster_group_resource_id"]),
            )
        )
    if "restore_to_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["restore_to_time"], pairs, f"{key_prefix}RestoreToTime"
        )
    if "use_latest_restorable_time" in value:
        pairs.append(
            (
                f"{key_prefix}UseLatestRestorableTime",
                "true" if value["use_latest_restorable_time"] else "false",
            )
        )


def deserialize_query(el: Element) -> RestoreDBClusterGroupToPointInTimeMessage:
    out: RestoreDBClusterGroupToPointInTimeMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    else:
        out["db_cluster_group_identifier"] = ""
    child_member_cluster_provisioning_configuration = el.find(
        "MemberClusterProvisioningConfiguration"
    )
    if child_member_cluster_provisioning_configuration is not None:
        import capo_rds.types.member_cluster_provisioning_configuration

        out["member_cluster_provisioning_configuration"] = (
            capo_rds.types.member_cluster_provisioning_configuration.deserialize_query(
                child_member_cluster_provisioning_configuration
            )
        )
    child_member_cluster_overrides = el.find("MemberClusterOverrides")
    if child_member_cluster_overrides is not None:
        import capo_rds.types.member_cluster_override_list

        out["member_cluster_overrides"] = (
            capo_rds.types.member_cluster_override_list.deserialize_query(
                child_member_cluster_overrides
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
    child_deletion_protection = el.find("DeletionProtection")
    if child_deletion_protection is not None:
        out["deletion_protection"] = (
            child_deletion_protection.text or ""
        ).lower() == "true"
    child_enable_routing = el.find("EnableRouting")
    if child_enable_routing is not None:
        out["enable_routing"] = (child_enable_routing.text or "").lower() == "true"
    child_routing_endpoint_configuration = el.find("RoutingEndpointConfiguration")
    if child_routing_endpoint_configuration is not None:
        import capo_rds.types.routing_endpoint_configuration

        out["routing_endpoint_configuration"] = (
            capo_rds.types.routing_endpoint_configuration.deserialize_query(
                child_routing_endpoint_configuration
            )
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_rds.types.tag_list

        out["tags"] = capo_rds.types.tag_list.deserialize_query(child_tags)
    child_tag_specifications = el.find("TagSpecifications")
    if child_tag_specifications is not None:
        import capo_rds.types.tag_specification_list

        out["tag_specifications"] = (
            capo_rds.types.tag_specification_list.deserialize_query(
                child_tag_specifications
            )
        )
    child_admin_username = el.find("AdminUsername")
    if child_admin_username is not None:
        out["admin_username"] = str(child_admin_username.text or "")
    child_admin_user_password = el.find("AdminUserPassword")
    if child_admin_user_password is not None:
        out["admin_user_password"] = str(child_admin_user_password.text or "")
    child_source_db_cluster_group_identifier = el.find("SourceDBClusterGroupIdentifier")
    if child_source_db_cluster_group_identifier is not None:
        out["source_db_cluster_group_identifier"] = str(
            child_source_db_cluster_group_identifier.text or ""
        )
    child_source_db_cluster_group_resource_id = el.find(
        "SourceDBClusterGroupResourceId"
    )
    if child_source_db_cluster_group_resource_id is not None:
        out["source_db_cluster_group_resource_id"] = str(
            child_source_db_cluster_group_resource_id.text or ""
        )
    child_restore_to_time = el.find("RestoreToTime")
    if child_restore_to_time is not None:
        import capo_rds.types.t_stamp

        out["restore_to_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_restore_to_time
        )
    child_use_latest_restorable_time = el.find("UseLatestRestorableTime")
    if child_use_latest_restorable_time is not None:
        out["use_latest_restorable_time"] = (
            child_use_latest_restorable_time.text or ""
        ).lower() == "true"
    return out


def redact_sensitive(
    value: RestoreDBClusterGroupToPointInTimeMessage,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "admin_user_password" in value:
        out["admin_user_password"] = "*** Sensitive Data Redacted ***"
    return out
