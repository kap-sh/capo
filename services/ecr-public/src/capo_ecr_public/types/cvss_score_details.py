"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CvssScoreDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.cvss_score_adjustment_list
    import capo_ecr_public.types.score
    import capo_ecr_public.types.scoring_vector
    import capo_ecr_public.types.source
    import capo_ecr_public.types.version


class CvssScoreDetails(TypedDict, closed=True):
    adjustments: NotRequired[
        "capo_ecr_public.types.cvss_score_adjustment_list.CvssScoreAdjustmentList"
    ]
    """<p>An object that contains details about the adjustments to the CVSS score.</p>"""
    score: "capo_ecr_public.types.score.Score"
    """<p>The CVSS score.</p>"""
    score_source: NotRequired["capo_ecr_public.types.source.Source"]
    """<p>The source of the CVSS data.</p>"""
    scoring_vector: NotRequired["capo_ecr_public.types.scoring_vector.ScoringVector"]
    """<p>The vector for the CVSS score.</p>"""
    version: NotRequired["capo_ecr_public.types.version.Version"]
    """<p>The CVSS version that's used in scoring.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CvssScoreDetails) -> dict:
    out: dict = {}
    if "adjustments" in value:
        import capo_ecr_public.types.cvss_score_adjustment_list

        out["adjustments"] = (
            capo_ecr_public.types.cvss_score_adjustment_list.serialize_aws_json_1_1(
                value["adjustments"]
            )
        )
    out["score"] = (
        "NaN"
        if value.get("score", 0) != value.get("score", 0)
        else "Infinity"
        if value.get("score", 0) == float("inf")
        else "-Infinity"
        if value.get("score", 0) == float("-inf")
        else value.get("score", 0)
    )
    if "score_source" in value:
        out["scoreSource"] = value["score_source"]
    if "scoring_vector" in value:
        out["scoringVector"] = value["scoring_vector"]
    if "version" in value:
        out["version"] = value["version"]
    return out


def deserialize_aws_json_1_1(data: dict) -> CvssScoreDetails:
    out: CvssScoreDetails = {}  # type: ignore[typeddict-item]
    if data.get("adjustments") is not None:
        import capo_ecr_public.types.cvss_score_adjustment_list

        out["adjustments"] = (
            capo_ecr_public.types.cvss_score_adjustment_list.deserialize_aws_json_1_1(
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
