"""Generated from Smithy shape ``com.amazonaws.glue#SchemaVersionErrorItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_details
    import capo_glue.types.version_long_number


class SchemaVersionErrorItem(TypedDict, closed=True):
    version_number: NotRequired["capo_glue.types.version_long_number.VersionLongNumber"]
    """<p>The version number of the schema.</p>"""
    error_details: NotRequired["capo_glue.types.error_details.ErrorDetails"]
    """<p>The details of the error for the schema version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaVersionErrorItem:
    out: SchemaVersionErrorItem = {}  # type: ignore[typeddict-item]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("ErrorDetails") is not None:
        import capo_glue.types.error_details

        out["error_details"] = capo_glue.types.error_details._deserialize_aws_json_1_1(
            data["ErrorDetails"]
        )
    return out
