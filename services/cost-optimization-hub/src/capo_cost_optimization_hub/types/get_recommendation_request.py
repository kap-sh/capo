"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#GetRecommendationRequest``."""

from typing_extensions import TypedDict


class GetRecommendationRequest(TypedDict, closed=True):
    recommendation_id: "str"
    """<p>The ID for the recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetRecommendationRequest) -> dict:
    out: dict = {}
    out["recommendationId"] = value["recommendation_id"]
    return out
