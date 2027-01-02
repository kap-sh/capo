"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeCodeBindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.__timestamp_iso8601
    import capo_schemas.types.code_generation_status


class DescribeCodeBindingResponse(TypedDict, closed=True):
    creation_date: NotRequired[
        "capo_schemas.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time and date that the code binding was created.</p>"""
    last_modified: NotRequired[
        "capo_schemas.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time that code bindings were modified.</p>"""
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    """<p>The version number of the schema.</p>"""
    status: NotRequired[
        "capo_schemas.types.code_generation_status.CodeGenerationStatus"
    ]
    """<p>The current status of code binding generation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCodeBindingResponse:
    out: DescribeCodeBindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreationDate") is not None:
        import capo_schemas.types.__timestamp_iso8601

        out["creation_date"] = capo_schemas.types.__timestamp_iso8601._deserialize_json(
            data["CreationDate"]
        )
    if data.get("LastModified") is not None:
        import capo_schemas.types.__timestamp_iso8601

        out["last_modified"] = capo_schemas.types.__timestamp_iso8601._deserialize_json(
            data["LastModified"]
        )
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("Status") is not None:
        import capo_schemas.types.code_generation_status

        out["status"] = capo_schemas.types.code_generation_status._deserialize_json(
            data["Status"]
        )
    return out
