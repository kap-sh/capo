"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeReplicationSubnetGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_subnet_groups
    import capo_database_migration_service.types.string


class DescribeReplicationSubnetGroupsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""
    replication_subnet_groups: NotRequired[
        "capo_database_migration_service.types.replication_subnet_groups.ReplicationSubnetGroups"
    ]
    """<p>A description of the replication subnet groups.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeReplicationSubnetGroupsResponse:
    out: DescribeReplicationSubnetGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("ReplicationSubnetGroups") is not None:
        import capo_database_migration_service.types.replication_subnet_groups

        out["replication_subnet_groups"] = (
            capo_database_migration_service.types.replication_subnet_groups._deserialize_aws_json_1_1(
                data["ReplicationSubnetGroups"]
            )
        )
    return out
