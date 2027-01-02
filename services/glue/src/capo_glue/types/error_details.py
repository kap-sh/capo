"""Generated from Smithy shape ``com.amazonaws.glue#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_code_string
    import capo_glue.types.error_message_string


class ErrorDetails(TypedDict, closed=True):
    error_code: NotRequired["capo_glue.types.error_code_string.ErrorCodeString"]
    """<p>The error code for an error.</p>"""
    error_message: NotRequired[
        "capo_glue.types.error_message_string.ErrorMessageString"
    ]
    """<p>The error message for an error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
