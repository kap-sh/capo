"""Generated from Smithy shape ``com.amazonaws.imagebuilder#SeverityCounts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.severity_count_number


class SeverityCounts(TypedDict, closed=True):
    all: NotRequired[
        "capo_imagebuilder.types.severity_count_number.SeverityCountNumber"
    ]
    """<p>The total number of findings across all severity levels for the specified filter.</p>"""
    critical: NotRequired[
        "capo_imagebuilder.types.severity_count_number.SeverityCountNumber"
    ]
    """<p>The number of critical severity findings for the specified filter.</p>"""
    high: NotRequired[
        "capo_imagebuilder.types.severity_count_number.SeverityCountNumber"
    ]
    """<p>The number of high severity findings for the specified filter.</p>"""
    medium: NotRequired[
        "capo_imagebuilder.types.severity_count_number.SeverityCountNumber"
    ]
    """<p>The number of medium severity findings for the specified filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SeverityCounts:
    out: SeverityCounts = {}  # type: ignore[typeddict-item]
    if data.get("all") is not None:
        out["all"] = data["all"]
    if data.get("critical") is not None:
        out["critical"] = data["critical"]
    if data.get("high") is not None:
        out["high"] = data["high"]
    if data.get("medium") is not None:
        out["medium"] = data["medium"]
    return out
