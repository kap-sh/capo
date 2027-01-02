"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CvssScoreDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.cvss_score_adjustment_list
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.non_negative_double


class CvssScoreDetails(TypedDict, closed=True):
    score_source: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The source for the CVSS score.</p>"""
    cvss_source: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The source of the CVSS data that the Amazon Inspector score for the finding is based on, for example NVD or a vendor security feed.</p>"""
    version: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The CVSS version that generated the score.</p>"""
    score: NotRequired["capo_imagebuilder.types.non_negative_double.NonNegativeDouble"]
    """<p>The CVSS score.</p>"""
    scoring_vector: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>A vector that measures the severity of the vulnerability.</p>"""
    adjustments: NotRequired[
        "capo_imagebuilder.types.cvss_score_adjustment_list.CvssScoreAdjustmentList"
    ]
    """<p>The adjustments that Amazon Inspector applied to the base CVSS score to produce its own score for the finding. The list is empty when Amazon Inspector made no adjustments.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CvssScoreDetails:
    out: CvssScoreDetails = {}  # type: ignore[typeddict-item]
    if data.get("scoreSource") is not None:
        out["score_source"] = data["scoreSource"]
    if data.get("cvssSource") is not None:
        out["cvss_source"] = data["cvssSource"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    if data.get("scoringVector") is not None:
        out["scoring_vector"] = data["scoringVector"]
    if data.get("adjustments") is not None:
        import capo_imagebuilder.types.cvss_score_adjustment_list

        out["adjustments"] = (
            capo_imagebuilder.types.cvss_score_adjustment_list._deserialize_json(
                data["adjustments"]
            )
        )
    return out
