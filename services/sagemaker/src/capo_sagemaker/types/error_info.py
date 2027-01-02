"""Generated from Smithy shape ``com.amazonaws.sagemaker#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.non_empty_string64
    import capo_sagemaker.types.non_empty_string256


class ErrorInfo(TypedDict, closed=True):
    code: NotRequired["capo_sagemaker.types.non_empty_string64.NonEmptyString64"]
    """<p>The error code for an invalid or failed operation.</p>"""
    reason: NotRequired["capo_sagemaker.types.non_empty_string256.NonEmptyString256"]
    """<p>The failure reason for the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    return out
