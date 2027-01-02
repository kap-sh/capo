"""Generated from Smithy shape ``com.amazonaws.glue#CheckSchemaVersionValidityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.is_version_valid
    import capo_glue.types.schema_validation_error


class CheckSchemaVersionValidityResponse(TypedDict, closed=True):
    valid: "capo_glue.types.is_version_valid.IsVersionValid"
    """<p>Return true, if the schema is valid and false otherwise.</p>"""
    error: NotRequired["capo_glue.types.schema_validation_error.SchemaValidationError"]
    """<p>A validation failure error message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CheckSchemaVersionValidityResponse:
    out: CheckSchemaVersionValidityResponse = {}  # type: ignore[typeddict-item]
    if data.get("Valid") is not None:
        out["valid"] = data["Valid"]
    else:
        out["valid"] = False
    if data.get("Error") is not None:
        out["error"] = data["Error"]
    return out
