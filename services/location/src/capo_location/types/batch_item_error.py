"""Generated from Smithy shape ``com.amazonaws.location#BatchItemError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.batch_item_error_code


class BatchItemError(TypedDict, closed=True):
    code: NotRequired["capo_location.types.batch_item_error_code.BatchItemErrorCode"]
    """<p>The error code associated with the batch request error.</p>"""
    message: NotRequired["str"]
    """<p>A message with the reason for the batch request error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchItemError:
    out: BatchItemError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
