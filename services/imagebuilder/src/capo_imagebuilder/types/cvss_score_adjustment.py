"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CvssScoreAdjustment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string


class CvssScoreAdjustment(TypedDict, closed=True):
    metric: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The metric that Amazon Inspector used to adjust the CVSS score.</p>"""
    reason: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The reason for the CVSS score adjustment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CvssScoreAdjustment:
    out: CvssScoreAdjustment = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        out["metric"] = data["metric"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
