"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeRefreshSchemasStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.refresh_schemas_status


class DescribeRefreshSchemasStatusResponse(TypedDict, closed=True):
    refresh_schemas_status: NotRequired[
        "capo_database_migration_service.types.refresh_schemas_status.RefreshSchemasStatus"
    ]
    """<p>The status of the schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRefreshSchemasStatusResponse:
    out: DescribeRefreshSchemasStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("RefreshSchemasStatus") is not None:
        import capo_database_migration_service.types.refresh_schemas_status

        out["refresh_schemas_status"] = (
            capo_database_migration_service.types.refresh_schemas_status._deserialize_aws_json_1_1(
                data["RefreshSchemasStatus"]
            )
        )
    return out
