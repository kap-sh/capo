"""Generated from Smithy shape ``com.amazonaws.pcs#ErrorInfo``."""

from typing_extensions import NotRequired, TypedDict


class ErrorInfo(TypedDict, closed=True):
    code: NotRequired["str"]
    """<p>The short-form error code.</p>"""
    message: NotRequired["str"]
    """<p>The detailed error information.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
