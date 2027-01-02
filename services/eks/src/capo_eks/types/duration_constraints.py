"""Generated from Smithy shape ``com.amazonaws.eks#DurationConstraints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string


class DurationConstraints(TypedDict, closed=True):
    min: NotRequired["capo_eks.types.string.String"]
    """<p>The minimum allowed duration value.</p>"""
    max: NotRequired["capo_eks.types.string.String"]
    """<p>The maximum allowed duration value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DurationConstraints:
    out: DurationConstraints = {}  # type: ignore[typeddict-item]
    if data.get("min") is not None:
        out["min"] = data["min"]
    if data.get("max") is not None:
        out["max"] = data["max"]
    return out
