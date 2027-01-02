"""Generated from Smithy shape ``com.amazonaws.neptunedata#StartMLModelTransformJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class StartMLModelTransformJobOutput(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique ID of the new model transform job.</p>"""
    arn: NotRequired["str"]
    """<p>The ARN of the model transform job.</p>"""
    creation_time_in_millis: NotRequired["int"]
    """<p>The creation time of the model transform job, in milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartMLModelTransformJobOutput:
    out: StartMLModelTransformJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTimeInMillis") is not None:
        out["creation_time_in_millis"] = data["creationTimeInMillis"]
    return out
