"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeReplicationTableStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_table_statistics_list
    import capo_database_migration_service.types.string


class DescribeReplicationTableStatisticsResponse(TypedDict, closed=True):
    replication_config_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name of the replication config.</p>"""
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""
    replication_table_statistics: NotRequired[
        "capo_database_migration_service.types.replication_table_statistics_list.ReplicationTableStatisticsList"
    ]
    """<p>Returns table statistics on the replication, including table name, rows inserted, rows updated, and rows deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeReplicationTableStatisticsResponse:
    out: DescribeReplicationTableStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationConfigArn") is not None:
        out["replication_config_arn"] = data["ReplicationConfigArn"]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("ReplicationTableStatistics") is not None:
        import capo_database_migration_service.types.replication_table_statistics_list

        out["replication_table_statistics"] = (
            capo_database_migration_service.types.replication_table_statistics_list._deserialize_aws_json_1_1(
                data["ReplicationTableStatistics"]
            )
        )
    return out
