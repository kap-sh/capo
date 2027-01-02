"""Generated from Smithy shape ``com.amazonaws.emr#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.error_data
    import capo_emr.types.string


class ErrorDetail(TypedDict, closed=True):
    error_code: NotRequired["capo_emr.types.string.String"]
    """<p>The name or code associated with the error.</p>"""
    error_data: NotRequired["capo_emr.types.error_data.ErrorData"]
    """<p>A list of key value pairs that provides contextual information about why an error occured.</p>"""
    error_message: NotRequired["capo_emr.types.string.String"]
    """<p>A message that describes the error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorData") is not None:
        import capo_emr.types.error_data

        out["error_data"] = capo_emr.types.error_data._deserialize_aws_json_1_1(
            data["ErrorData"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
