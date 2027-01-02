"""Generated from Smithy shape ``com.amazonaws.appsync#GetSchemaCreationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.schema_status
    import capo_appsync.types.string


class GetSchemaCreationStatusResponse(TypedDict, closed=True):
    status: NotRequired["capo_appsync.types.schema_status.SchemaStatus"]
    """<p>The current state of the schema (PROCESSING, FAILED, SUCCESS, or NOT_APPLICABLE). When the schema is in the ACTIVE state, you can add data.</p>"""
    details: NotRequired["capo_appsync.types.string.String"]
    """<p>Detailed information about the status of the schema creation operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSchemaCreationStatusResponse:
    out: GetSchemaCreationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appsync.types.schema_status

        out["status"] = capo_appsync.types.schema_status._deserialize_json(
            data["status"]
        )
    if data.get("details") is not None:
        out["details"] = data["details"]
    return out
