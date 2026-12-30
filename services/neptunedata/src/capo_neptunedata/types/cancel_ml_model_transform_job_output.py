"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelMLModelTransformJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class CancelMLModelTransformJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>the status of the cancelation.</p>"""


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> CancelMLModelTransformJobOutput:
    out: CancelMLModelTransformJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
