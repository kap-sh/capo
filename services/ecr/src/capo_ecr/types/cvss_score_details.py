"""Generated from Smithy shape ``com.amazonaws.ecr#CvssScoreDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.cvss_score_adjustment_list
    import capo_ecr.types.score
    import capo_ecr.types.scoring_vector
    import capo_ecr.types.source
    import capo_ecr.types.version


class CvssScoreDetails(TypedDict, closed=True):
    adjustments: NotRequired[
        "capo_ecr.types.cvss_score_adjustment_list.CvssScoreAdjustmentList"
    ]
    """<p>An object that contains details about adjustment Amazon Inspector made to the CVSS score.</p>"""
    score: "capo_ecr.types.score.Score"
    """<p>The CVSS score.</p>"""
    score_source: NotRequired["capo_ecr.types.source.Source"]
    """<p>The source for the CVSS score.</p>"""
    scoring_vector: NotRequired["capo_ecr.types.scoring_vector.ScoringVector"]
    """<p>The vector for the CVSS score.</p>"""
    version: NotRequired["capo_ecr.types.version.Version"]
    """<p>The CVSS version used in scoring.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CvssScoreDetails:
    out: CvssScoreDetails = {}  # type: ignore[typeddict-item]
    if data.get("adjustments") is not None:
        import capo_ecr.types.cvss_score_adjustment_list

        out["adjustments"] = (
            capo_ecr.types.cvss_score_adjustment_list._deserialize_aws_json_1_1(
                data["adjustments"]
            )
        )
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    else:
        out["score"] = 0
    if data.get("scoreSource") is not None:
        out["score_source"] = data["scoreSource"]
    if data.get("scoringVector") is not None:
        out["scoring_vector"] = data["scoringVector"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
