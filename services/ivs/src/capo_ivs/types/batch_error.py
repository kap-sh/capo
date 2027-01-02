"""Generated from Smithy shape ``com.amazonaws.ivs#BatchError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.error_code
    import capo_ivs.types.error_message
    import capo_ivs.types.resource_arn


class BatchError(TypedDict, closed=True):
    arn: NotRequired["capo_ivs.types.resource_arn.ResourceArn"]
    """<p>ARN of an IVS resource; e.g., channel.</p>"""
    code: NotRequired["capo_ivs.types.error_code.errorCode"]
    """<p>Error code.</p>"""
    message: NotRequired["capo_ivs.types.error_message.errorMessage"]
    """<p>Error message, determined by the application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchError:
    out: BatchError = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
