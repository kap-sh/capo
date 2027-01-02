"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationResourceExclusion``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_resource_arn


class RecommendationResourceExclusion(TypedDict, closed=True):
    arn: "capo_trustedadvisor.types.recommendation_resource_arn.RecommendationResourceArn"
    """<p>The ARN of the Recommendation Resource</p>"""
    is_excluded: "bool"
    """<p>The exclusion status</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationResourceExclusion) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    out["isExcluded"] = value["is_excluded"]
    return out
