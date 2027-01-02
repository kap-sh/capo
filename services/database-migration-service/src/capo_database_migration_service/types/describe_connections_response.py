"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.connection_list
    import capo_database_migration_service.types.string


class DescribeConnectionsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p> An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""
    connections: NotRequired[
        "capo_database_migration_service.types.connection_list.ConnectionList"
    ]
    """<p>A description of the connections.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeConnectionsResponse:
    out: DescribeConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("Connections") is not None:
        import capo_database_migration_service.types.connection_list

        out["connections"] = (
            capo_database_migration_service.types.connection_list._deserialize_aws_json_1_1(
                data["Connections"]
            )
        )
    return out
