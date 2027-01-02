"""Generated from Smithy shape ``com.amazonaws.neptunedata#StartMLDataProcessingJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class StartMLDataProcessingJobOutput(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique ID of the new data processing job.</p>"""
    arn: NotRequired["str"]
    """<p>The ARN of the data processing job.</p>"""
    creation_time_in_millis: NotRequired["int"]
    """<p>The time it took to create the new processing job, in milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartMLDataProcessingJobOutput:
    out: StartMLDataProcessingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTimeInMillis") is not None:
        out["creation_time_in_millis"] = data["creationTimeInMillis"]
    return out
