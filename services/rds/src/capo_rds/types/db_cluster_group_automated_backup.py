"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupAutomatedBackup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.backup_window
    import capo_rds.types.db_cluster_group_arn
    import capo_rds.types.db_cluster_group_automated_backup_arn
    import capo_rds.types.db_cluster_group_automated_backup_status
    import capo_rds.types.db_cluster_group_engine
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.db_cluster_group_region
    import capo_rds.types.db_cluster_group_resource_id
    import capo_rds.types.integer_optional
    import capo_rds.types.restore_window
    import capo_rds.types.t_stamp
    import capo_rds.types.tag_list


class DBClusterGroupAutomatedBackup(TypedDict, closed=True):
    engine: NotRequired["capo_rds.types.db_cluster_group_engine.DBClusterGroupEngine"]
    """<p>The database engine used by the DB cluster group.</p>"""
    db_cluster_group_automated_backup_arn: NotRequired[
        "capo_rds.types.db_cluster_group_automated_backup_arn.DBClusterGroupAutomatedBackupArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the automated backups of the DB cluster group.</p>"""
    db_cluster_group_arn: NotRequired[
        "capo_rds.types.db_cluster_group_arn.DBClusterGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) for the DB cluster group.</p>"""
    db_cluster_group_identifier: NotRequired[
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    ]
    """<p>The identifier of the DB cluster group.</p>"""
    db_cluster_group_resource_id: NotRequired[
        "capo_rds.types.db_cluster_group_resource_id.DBClusterGroupResourceId"
    ]
    """<p>The resource ID of the DB cluster group.</p>"""
    restore_window: NotRequired["capo_rds.types.restore_window.RestoreWindow"]
    """<p>The earliest and latest times to which you can restore the DB cluster group from these automated backups.</p>"""
    region: NotRequired["capo_rds.types.db_cluster_group_region.DBClusterGroupRegion"]
    """<p>The Amazon Web Services Region of the automated backups.</p>"""
    status: NotRequired[
        "capo_rds.types.db_cluster_group_automated_backup_status.DBClusterGroupAutomatedBackupStatus"
    ]
    """<p>The status of the automated backups.</p> <p>Valid Values:</p> <ul> <li> <p> <code>creating</code> - Amazon RDS is creating the automated backups.</p> </li> <li> <p> <code>active</code> - Amazon RDS is backing up the DB cluster group.</p> </li> <li> <p> <code>retained</code> - The DB cluster group was deleted and Amazon RDS kept its automated backups.</p> </li> <li> <p> <code>deleting</code> - Amazon RDS is deleting the automated backups.</p> </li> </ul> <p>The status is <code>retained</code> for the automated backups of a deleted DB cluster group.</p>"""
    backup_retention_period: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which the automated backups are retained.</p>"""
    preferred_backup_window: NotRequired["capo_rds.types.backup_window.BackupWindow"]
    """<p>The daily time range during which automated backups are created, in Universal Coordinated Time (UTC).</p>"""
    db_cluster_group_create_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the DB cluster group was created, in Universal Coordinated Time (UTC).</p>"""
    tag_list: NotRequired["capo_rds.types.tag_list.TagList"]
    """<p>The tags assigned to the automated backups of the DB cluster group.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupAutomatedBackup, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "engine" in value:
        import capo_rds.types.db_cluster_group_engine

        capo_rds.types.db_cluster_group_engine.serialize_query(
            value["engine"], pairs, f"{key_prefix}Engine"
        )
    if "db_cluster_group_automated_backup_arn" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupAutomatedBackupArn",
                str(value["db_cluster_group_automated_backup_arn"]),
            )
        )
    if "db_cluster_group_arn" in value:
        pairs.append(
            (f"{key_prefix}DBClusterGroupArn", str(value["db_cluster_group_arn"]))
        )
    if "db_cluster_group_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupIdentifier",
                str(value["db_cluster_group_identifier"]),
            )
        )
    if "db_cluster_group_resource_id" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupResourceId",
                str(value["db_cluster_group_resource_id"]),
            )
        )
    if "restore_window" in value:
        import capo_rds.types.restore_window

        capo_rds.types.restore_window.serialize_query(
            value["restore_window"], pairs, f"{key_prefix}RestoreWindow"
        )
    if "region" in value:
        pairs.append((f"{key_prefix}Region", str(value["region"])))
    if "status" in value:
        import capo_rds.types.db_cluster_group_automated_backup_status

        capo_rds.types.db_cluster_group_automated_backup_status.serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "backup_retention_period" in value:
        pairs.append(
            (
                f"{key_prefix}BackupRetentionPeriod",
                str(value["backup_retention_period"]),
            )
        )
    if "preferred_backup_window" in value:
        pairs.append(
            (
                f"{key_prefix}PreferredBackupWindow",
                str(value["preferred_backup_window"]),
            )
        )
    if "db_cluster_group_create_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["db_cluster_group_create_time"],
            pairs,
            f"{key_prefix}DBClusterGroupCreateTime",
        )
    if "tag_list" in value:
        import capo_rds.types.tag_list

        capo_rds.types.tag_list.serialize_query(
            value["tag_list"], pairs, f"{key_prefix}TagList"
        )


def deserialize_query(el: Element) -> DBClusterGroupAutomatedBackup:
    out: DBClusterGroupAutomatedBackup = {}  # type: ignore[typeddict-item]
    child_engine = el.find("Engine")
    if child_engine is not None:
        import capo_rds.types.db_cluster_group_engine

        out["engine"] = capo_rds.types.db_cluster_group_engine.deserialize_query(
            child_engine
        )
    child_db_cluster_group_automated_backup_arn = el.find(
        "DBClusterGroupAutomatedBackupArn"
    )
    if child_db_cluster_group_automated_backup_arn is not None:
        out["db_cluster_group_automated_backup_arn"] = str(
            child_db_cluster_group_automated_backup_arn.text or ""
        )
    child_db_cluster_group_arn = el.find("DBClusterGroupArn")
    if child_db_cluster_group_arn is not None:
        out["db_cluster_group_arn"] = str(child_db_cluster_group_arn.text or "")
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
    child_restore_window = el.find("RestoreWindow")
    if child_restore_window is not None:
        import capo_rds.types.restore_window

        out["restore_window"] = capo_rds.types.restore_window.deserialize_query(
            child_restore_window
        )
    child_region = el.find("Region")
    if child_region is not None:
        out["region"] = str(child_region.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_rds.types.db_cluster_group_automated_backup_status

        out["status"] = (
            capo_rds.types.db_cluster_group_automated_backup_status.deserialize_query(
                child_status
            )
        )
    child_backup_retention_period = el.find("BackupRetentionPeriod")
    if child_backup_retention_period is not None:
        out["backup_retention_period"] = int(child_backup_retention_period.text or "")
    child_preferred_backup_window = el.find("PreferredBackupWindow")
    if child_preferred_backup_window is not None:
        out["preferred_backup_window"] = str(child_preferred_backup_window.text or "")
    child_db_cluster_group_create_time = el.find("DBClusterGroupCreateTime")
    if child_db_cluster_group_create_time is not None:
        import capo_rds.types.t_stamp

        out["db_cluster_group_create_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_db_cluster_group_create_time
        )
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_rds.types.tag_list

        out["tag_list"] = capo_rds.types.tag_list.deserialize_query(child_tag_list)
    return out
