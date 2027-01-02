"""Generated from Smithy shape ``com.amazonaws.neptunedata#CancelGremlinQueryOutput``."""

from typing_extensions import NotRequired, TypedDict


class CancelGremlinQueryOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the cancelation</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelGremlinQueryOutput:
    out: CancelGremlinQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
