"""Generated from Smithy shape ``com.amazonaws.neptunedata#CreateMLEndpointOutput``."""

from typing_extensions import NotRequired, TypedDict


class CreateMLEndpointOutput(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The unique ID of the new inference endpoint.</p>"""
    arn: NotRequired["str"]
    """<p>The ARN for the new inference endpoint.</p>"""
    creation_time_in_millis: NotRequired["int"]
    """<p>The endpoint creation time, in milliseconds.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMLEndpointOutput:
    out: CreateMLEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("creationTimeInMillis") is not None:
        out["creation_time_in_millis"] = data["creationTimeInMillis"]
    return out
