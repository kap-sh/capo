"""Generated from Smithy shape ``com.amazonaws.schemas#SchemaVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.type


class SchemaVersionSummary(TypedDict, closed=True):
    schema_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the schema version.</p>"""
    schema_name: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The name of the schema.</p>"""
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The version number of the schema.</p>"""
    type: NotRequired["capo_schemas.types.type.Type"]
    """<p>The type of schema.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SchemaVersionSummary:
    out: SchemaVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("Type") is not None:
        import capo_schemas.types.type

        out["type"] = capo_schemas.types.type._deserialize_json(data["Type"])
    return out
