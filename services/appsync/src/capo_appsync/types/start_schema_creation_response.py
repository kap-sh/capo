"""Generated from Smithy shape ``com.amazonaws.appsync#StartSchemaCreationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.schema_status


class StartSchemaCreationResponse(TypedDict, closed=True):
    status: NotRequired["capo_appsync.types.schema_status.SchemaStatus"]
    """<p>The current state of the schema (PROCESSING, FAILED, SUCCESS, or NOT_APPLICABLE). When the schema is in the ACTIVE state, you can add data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSchemaCreationResponse:
    out: StartSchemaCreationResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_appsync.types.schema_status

        out["status"] = capo_appsync.types.schema_status._deserialize_json(
            data["status"]
        )
    return out
