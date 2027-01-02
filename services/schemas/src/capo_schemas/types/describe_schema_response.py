"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.__timestamp_iso8601
    import capo_schemas.types.tags


class DescribeSchemaResponse(TypedDict, closed=True):
    content: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The source of the schema definition.</p>"""
    description: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The description of the schema.</p>"""
    last_modified: NotRequired[
        "capo_schemas.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time that schema was modified.</p>"""
    schema_arn: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The ARN of the schema.</p>"""
    schema_name: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The name of the schema.</p>"""
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The version number of the schema</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the resource.</p>"""
    type: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The type of the schema.</p>"""
    version_created_date: NotRequired[
        "capo_schemas.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date the schema version was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSchemaResponse:
    out: DescribeSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LastModified") is not None:
        import capo_schemas.types.__timestamp_iso8601

        out["last_modified"] = capo_schemas.types.__timestamp_iso8601._deserialize_json(
            data["LastModified"]
        )
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("tags") is not None:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._deserialize_json(data["tags"])
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("VersionCreatedDate") is not None:
        import capo_schemas.types.__timestamp_iso8601

        out["version_created_date"] = (
            capo_schemas.types.__timestamp_iso8601._deserialize_json(
                data["VersionCreatedDate"]
            )
        )
    return out
