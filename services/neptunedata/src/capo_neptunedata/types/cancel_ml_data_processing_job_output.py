"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelMLDataProcessingJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class CancelMLDataProcessingJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the cancellation request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelMLDataProcessingJobOutput:
    out: CancelMLDataProcessingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
