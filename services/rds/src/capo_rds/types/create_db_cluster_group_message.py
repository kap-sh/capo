"""Generated from Smithy shape ``com.amazonaws.rds#CreateDBClusterGroupMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.integer_optional
    import capo_rds.types.routing_endpoint_configuration
    import capo_rds.types.sensitive_string
    import capo_rds.types.string
    import capo_rds.types.tag_list
    import capo_rds.types.tag_specification_list


class CreateDBClusterGroupMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier for the new DB cluster group. This parameter is stored as a lowercase string.</p> <p>Constraints:</p> <ul> <li> <p>Must contain from 1 to 63 letters, numbers, or hyphens.</p> </li> <li> <p>First character must be a letter.</p> </li> <li> <p>Can't end with a hyphen or contain two consecutive hyphens.</p> </li> <li> <p>Must be unique for all DB cluster groups owned by your Amazon Web Services account in the current Amazon Web Services Region.</p> </li> </ul>"""
    engine: "capo_rds.types.string.String"
    """<p>The database engine to use for the DB cluster group. All member DB clusters must use this engine.</p> <p>Valid Values:</p> <ul> <li> <p> <code>aurora-mysql</code> - Aurora MySQL-Compatible Edition</p> </li> <li> <p> <code>aurora-postgresql</code> - Aurora PostgreSQL-Compatible Edition</p> </li> </ul>"""
    preferred_maintenance_window: NotRequired["capo_rds.types.string.String"]
    """<p>The weekly time range during which system maintenance can occur for the DB cluster group, in Universal Coordinated Time (UTC).</p> <p>Format: <code>ddd:hh24:mi-ddd:hh24:mi</code> </p> <p>Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.</p> <p>Default: A 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, occurring on a random day of the week, which doesn't overlap the preferred backup window.</p> <p>Constraints: Must be at least 30 minutes. Must not overlap the preferred backup window.</p> <p>The maintenance window of the DB cluster group can overlap the maintenance windows of its member DB clusters.</p>"""
    copy_tags_to_snapshot: NotRequired[
        "capo_rds.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to copy all tags from the DB cluster group to snapshots of the DB cluster group. The default is not to copy them.</p>"""
    preferred_backup_window: NotRequired["capo_rds.types.string.String"]
    """<p>The daily time range during which automated backups are created for the DB cluster group, in Universal Coordinated Time (UTC).</p> <p>Format: <code>hh24:mi-hh24:mi</code> </p> <p>Default: A 30-minute window selected at random from an 8-hour block of time for each Amazon Web Services Region, which doesn't overlap the preferred maintenance window.</p> <p>Constraints: Must be at least 30 minutes. Must not overlap the preferred maintenance window of the DB cluster group.</p>"""
    backup_retention_period: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which automated backups of the DB cluster group are retained.</p> <p>Default: 1</p> <p>Constraints: Must be a value from 1 to 35.</p>"""
    deletion_protection: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether the DB cluster group has deletion protection enabled. You can't delete the DB cluster group when deletion protection is enabled. By default, deletion protection isn't enabled.</p>"""
    enable_routing: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to enable routing for the DB cluster group. When routing is enabled, Amazon RDS creates a routing endpoint that applications connect to instead of connecting to each member DB cluster.</p> <p>When you enable routing, you must specify <code>VpcSubnetIds</code> in <code>RoutingEndpointConfiguration</code>, and you must specify <code>AdminUsername</code> and <code>AdminUserPassword</code>.</p> <p>Default: <code>false</code> </p>"""
    routing_endpoint_configuration: NotRequired[
        "capo_rds.types.routing_endpoint_configuration.RoutingEndpointConfiguration"
    ]
    """<p>The settings of the routing endpoint. Specify this parameter only when <code>EnableRouting</code> is <code>true</code>, and include <code>VpcSubnetIds</code>.</p>"""
    tags: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>Tags to assign to the DB cluster group.</p>"""
    tag_specifications: NotRequired[
        "capo_rds.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>Tags to assign to resources associated with the DB cluster group.</p>"""
    admin_username: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the admin user that the routing endpoint uses to connect to the member DB clusters.</p> <p>If you specify <code>AdminUsername</code>, you must also specify <code>AdminUserPassword</code>.</p> <p>Default: None. An admin user is required when you enable routing.</p>"""
    admin_user_password: NotRequired["capo_rds.types.sensitive_string.SensitiveString"]
    """<p>The password for the admin user that the routing endpoint uses to connect to the member DB clusters.</p> <p>If you specify <code>AdminUserPassword</code>, you must also specify <code>AdminUsername</code>.</p> <p>Default: None. An admin user is required when you enable routing.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: CreateDBClusterGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupIdentifier",
            str(value["db_cluster_group_identifier"]),
        )
    )
    pairs.append((f"{key_prefix}Engine", str(value["engine"])))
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


def deserialize_query(el: Element) -> CreateDBClusterGroupMessage:
    out: CreateDBClusterGroupMessage = {}  # type: ignore[typeddict-item]
    child_db_cluster_group_identifier = el.find("DBClusterGroupIdentifier")
    if child_db_cluster_group_identifier is not None:
        out["db_cluster_group_identifier"] = str(
            child_db_cluster_group_identifier.text or ""
        )
    else:
        out["db_cluster_group_identifier"] = ""
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    else:
        out["engine"] = ""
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
    return out


def redact_sensitive(value: CreateDBClusterGroupMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "admin_user_password" in value:
        out["admin_user_password"] = "*** Sensitive Data Redacted ***"
    return out
