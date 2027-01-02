"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeReplicationInstanceTaskLogsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_instance_task_logs_list
    import capo_database_migration_service.types.string


class DescribeReplicationInstanceTaskLogsResponse(TypedDict, closed=True):
    replication_instance_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the replication instance.</p>"""
    replication_instance_task_logs: NotRequired[
        "capo_database_migration_service.types.replication_instance_task_logs_list.ReplicationInstanceTaskLogsList"
    ]
    """<p>An array of replication task log metadata. Each member of the array contains the replication task name, ARN, and task log size (in bytes). </p>"""
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeReplicationInstanceTaskLogsResponse:
    out: DescribeReplicationInstanceTaskLogsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationInstanceArn") is not None:
        out["replication_instance_arn"] = data["ReplicationInstanceArn"]
    if data.get("ReplicationInstanceTaskLogs") is not None:
        import capo_database_migration_service.types.replication_instance_task_logs_list

        out["replication_instance_task_logs"] = (
            capo_database_migration_service.types.replication_instance_task_logs_list._deserialize_aws_json_1_1(
                data["ReplicationInstanceTaskLogs"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
