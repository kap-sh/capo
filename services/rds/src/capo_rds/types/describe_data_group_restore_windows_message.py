"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDataGroupRestoreWindowsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.data_group_identifier
    import capo_rds.types.db_cluster_automated_backups_arn
    import capo_rds.types.integer_optional
    import capo_rds.types.marker
    import capo_rds.types.t_stamp


class DescribeDataGroupRestoreWindowsMessage(TypedDict, closed=True):
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The data group to return restore windows for. You can specify:</p> <ul> <li> <p>The data group identifier.</p> </li> <li> <p>The data group ARN.</p> </li> </ul>"""
    db_cluster_automated_backups_arn: NotRequired[
        "capo_rds.types.db_cluster_automated_backups_arn.DBClusterAutomatedBackupsArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the automated backup of the DB cluster to return data group restore windows for.</p> <p>If you specify this parameter, you must also specify <code>RestoreToTime</code>.</p>"""
    restore_to_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time to return restore windows for, in Universal Coordinated Time (UTC).</p> <p>If you specify <code>DataGroupIdentifier</code>, Amazon RDS returns the restore window of the data group that contains this time. If you specify <code>DBClusterAutomatedBackupsArn</code>, Amazon RDS returns the data groups that the automated backup contains at this time.</p> <p>Required if you specify <code>DBClusterAutomatedBackupsArn</code>.</p>"""
    max_records: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, the response includes a pagination token called a marker that you can use to retrieve the remaining results.</p> <p>Default: 100</p> <p>Constraints: Minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_rds.types.marker.Marker"]
    """<p>An optional pagination token provided by a previous <code>DescribeDataGroupRestoreWindows</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: DescribeDataGroupRestoreWindowsMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )
    if "db_cluster_automated_backups_arn" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterAutomatedBackupsArn",
                str(value["db_cluster_automated_backups_arn"]),
            )
        )
    if "restore_to_time" in value:
        import capo_rds.types.t_stamp

        capo_rds.types.t_stamp.serialize_query(
            value["restore_to_time"], pairs, f"{key_prefix}RestoreToTime"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(el: Element) -> DescribeDataGroupRestoreWindowsMessage:
    out: DescribeDataGroupRestoreWindowsMessage = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    child_db_cluster_automated_backups_arn = el.find("DBClusterAutomatedBackupsArn")
    if child_db_cluster_automated_backups_arn is not None:
        out["db_cluster_automated_backups_arn"] = str(
            child_db_cluster_automated_backups_arn.text or ""
        )
    child_restore_to_time = el.find("RestoreToTime")
    if child_restore_to_time is not None:
        import capo_rds.types.t_stamp

        out["restore_to_time"] = capo_rds.types.t_stamp.deserialize_query(
            child_restore_to_time
        )
    child_max_records = el.find("MaxRecords")
    if child_max_records is not None:
        out["max_records"] = int(child_max_records.text or "")
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
