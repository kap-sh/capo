"""Generated from Smithy shape ``com.amazonaws.glue#RegisterSchemaVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_version_id_string
    import capo_glue.types.schema_version_status
    import capo_glue.types.version_long_number


class RegisterSchemaVersionResponse(TypedDict, closed=True):
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The unique ID that represents the version of this schema.</p>"""
    version_number: NotRequired["capo_glue.types.version_long_number.VersionLongNumber"]
    """<p>The version of this schema (for sync flow only, in case this is the first version).</p>"""
    status: NotRequired["capo_glue.types.schema_version_status.SchemaVersionStatus"]
    """<p>The status of the schema version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterSchemaVersionResponse:
    out: RegisterSchemaVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaVersionId") is not None:
        out["schema_version_id"] = data["SchemaVersionId"]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("Status") is not None:
        import capo_glue.types.schema_version_status

        out["status"] = capo_glue.types.schema_version_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
