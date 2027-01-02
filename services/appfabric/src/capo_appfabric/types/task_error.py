"""Generated from Smithy shape ``com.amazonaws.appfabric#TaskError``."""

from typing_extensions import NotRequired, TypedDict


class TaskError(TypedDict, closed=True):
    error_code: NotRequired["str"]
    """<p>The code of the error.</p>"""
    error_message: NotRequired["str"]
    """<p>The message of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskError:
    out: TaskError = {}  # type: ignore[typeddict-item]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
