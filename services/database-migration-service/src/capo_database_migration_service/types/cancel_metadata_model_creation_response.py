"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CancelMetadataModelCreationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.schema_conversion_request


class CancelMetadataModelCreationResponse(TypedDict, closed=True):
    request: NotRequired[
        "capo_database_migration_service.types.schema_conversion_request.SchemaConversionRequest"
    ]
    """<p>The metadata model creation request.</p> <note> <p>DMS never populates the <code>ExportSqlDetails</code> field for this operation.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelMetadataModelCreationResponse:
    out: CancelMetadataModelCreationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Request") is not None:
        import capo_database_migration_service.types.schema_conversion_request

        out["request"] = (
            capo_database_migration_service.types.schema_conversion_request._deserialize_aws_json_1_1(
                data["Request"]
            )
        )
    return out
