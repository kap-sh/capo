"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatsDetectedItemCount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer


class ThreatsDetectedItemCount(TypedDict, closed=True):
    files: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of infected files.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThreatsDetectedItemCount:
    out: ThreatsDetectedItemCount = {}  # type: ignore[typeddict-item]
    if data.get("files") is not None:
        out["files"] = data["files"]
    return out
