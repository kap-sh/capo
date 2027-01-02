"""Generated from Smithy shape ``com.amazonaws.guardduty#ScannedItemCount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer


class ScannedItemCount(TypedDict, closed=True):
    total_gb: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total GB of files scanned for malware.</p>"""
    files: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Number of files scanned.</p>"""
    volumes: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of scanned volumes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScannedItemCount:
    out: ScannedItemCount = {}  # type: ignore[typeddict-item]
    if data.get("totalGb") is not None:
        out["total_gb"] = data["totalGb"]
    if data.get("files") is not None:
        out["files"] = data["files"]
    if data.get("volumes") is not None:
        out["volumes"] = data["volumes"]
    return out
