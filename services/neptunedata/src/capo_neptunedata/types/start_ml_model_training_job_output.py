"""Generated from Smithy shape ``com.amazonaws.neptunedata#StartMLModelTrainingJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class StartMLModelTrainingJobOutput(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique ID of the new model training job.</p>"""
    arn: NotRequired["str"]
    """<p>The ARN of the new model training job.</p>"""
    creation_time_in_millis: NotRequired["int"]
    """<p>The model training job creation time, in milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartMLModelTrainingJobOutput:
    out: StartMLModelTrainingJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTimeInMillis") is not None:
        out["creation_time_in_millis"] = data["creationTimeInMillis"]
    return out
