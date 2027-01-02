"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeDataMigrationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.data_migrations
    import capo_database_migration_service.types.marker


class DescribeDataMigrationsResponse(TypedDict, closed=True):
    data_migrations: NotRequired[
        "capo_database_migration_service.types.data_migrations.DataMigrations"
    ]
    """<p>Returns information about the data migrations used in the project.</p>"""
    marker: NotRequired["capo_database_migration_service.types.marker.Marker"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataMigrationsResponse:
    out: DescribeDataMigrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataMigrations") is not None:
        import capo_database_migration_service.types.data_migrations

        out["data_migrations"] = (
            capo_database_migration_service.types.data_migrations._deserialize_aws_json_1_1(
                data["DataMigrations"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out


def _redact_sensitive(value: DescribeDataMigrationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data_migrations" in value:
        import capo_database_migration_service.types.data_migrations

        out["data_migrations"] = (
            capo_database_migration_service.types.data_migrations._redact_sensitive(
                value["data_migrations"]
            )
        )
    return out
