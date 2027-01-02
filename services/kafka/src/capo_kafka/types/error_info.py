"""Generated from Smithy shape ``com.amazonaws.kafka#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class ErrorInfo(TypedDict, closed=True):
    error_code: NotRequired["capo_kafka.types.__string.__string"]
    """<p>A number describing the error programmatically.</p>"""
    error_string: NotRequired["capo_kafka.types.__string.__string"]
    """<p>An optional field to provide more details about the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorString") is not None:
        out["error_string"] = data["errorString"]
    return out
