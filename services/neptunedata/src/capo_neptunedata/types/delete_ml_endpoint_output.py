"""Generated from Smithy shape ``com.amazonaws.neptunedata#DeleteMLEndpointOutput``."""

from typing_extensions import NotRequired, TypedDict


class DeleteMLEndpointOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the cancellation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteMLEndpointOutput:
    out: DeleteMLEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
