"""Generated from Smithy shape ``com.amazonaws.schemas#SearchSchemaVersionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.__timestamp_iso8601
    import capo_schemas.types.type


class SearchSchemaVersionSummary(TypedDict, closed=True):
    created_date: NotRequired[
        "capo_schemas.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date the schema version was created.</p>"""
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The version number of the schema</p>"""
    type: NotRequired["capo_schemas.types.type.Type"]
    """<p>The type of schema.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchSchemaVersionSummary:
    out: SearchSchemaVersionSummary = {}  # type: ignore[typeddict-item]
    if data.get("CreatedDate") is not None:
        import capo_schemas.types.__timestamp_iso8601

        out["created_date"] = capo_schemas.types.__timestamp_iso8601._deserialize_json(
            data["CreatedDate"]
        )
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("Type") is not None:
        import capo_schemas.types.type

        out["type"] = capo_schemas.types.type._deserialize_json(data["Type"])
    return out
