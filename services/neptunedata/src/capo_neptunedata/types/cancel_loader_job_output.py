"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelLoaderJobOutput``."""

from typing_extensions import NotRequired, TypedDict


class CancelLoaderJobOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The cancellation status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelLoaderJobOutput:
    out: CancelLoaderJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
