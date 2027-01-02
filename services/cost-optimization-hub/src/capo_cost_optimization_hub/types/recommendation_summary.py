"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RecommendationSummary``."""

from typing_extensions import NotRequired, TypedDict


class RecommendationSummary(TypedDict, closed=True):
    group: NotRequired["str"]
    """<p>The grouping of recommendations.</p>"""
    estimated_monthly_savings: NotRequired["float"]
    """<p>The estimated total savings resulting from modifications, on a monthly basis.</p>"""
    recommendation_count: NotRequired["int"]
    """<p>The total number of instance recommendations.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RecommendationSummary:
    out: RecommendationSummary = {}  # type: ignore[typeddict-item]
    if data.get("group") is not None:
        out["group"] = data["group"]
    if data.get("estimatedMonthlySavings") is not None:
        out["estimated_monthly_savings"] = float(data["estimatedMonthlySavings"])
    if data.get("recommendationCount") is not None:
        out["recommendation_count"] = data["recommendationCount"]
    return out
