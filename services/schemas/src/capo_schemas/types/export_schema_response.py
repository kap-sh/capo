"""Generated from Smithy shape ``com.amazonaws.schemas#ExportSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class ExportSchemaResponse(TypedDict, closed=True):
    content: NotRequired["capo_schemas.types.__string.__string"]
    schema_arn: NotRequired["capo_schemas.types.__string.__string"]
    schema_name: NotRequired["capo_schemas.types.__string.__string"]
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    type: NotRequired["capo_schemas.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportSchemaResponse:
    out: ExportSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
