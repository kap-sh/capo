"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationCostOptimizingAggregates``."""

from typing_extensions import TypedDict


class RecommendationCostOptimizingAggregates(TypedDict, closed=True):
    estimated_monthly_savings: "float"
    """<p>The estimated monthly savings</p>"""
    estimated_percent_monthly_savings: "float"
    """<p>The estimated percently monthly savings</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationCostOptimizingAggregates:
    out: RecommendationCostOptimizingAggregates = {}  # type: ignore[typeddict-item]
    if data.get("estimatedMonthlySavings") is not None:
        out["estimated_monthly_savings"] = float(data["estimatedMonthlySavings"])
    else:
        out["estimated_monthly_savings"] = 0.0
    if data.get("estimatedPercentMonthlySavings") is not None:
        out["estimated_percent_monthly_savings"] = float(
            data["estimatedPercentMonthlySavings"]
        )
    else:
        out["estimated_percent_monthly_savings"] = 0.0
    return out
