"""Generated from Smithy shape ``com.amazonaws.costexplorer#TerminateRecommendationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class TerminateRecommendationDetail(TypedDict, closed=True):
    estimated_monthly_savings: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings that result from modification, on a monthly basis.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code that Amazon Web Services used to calculate the costs for this instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TerminateRecommendationDetail:
    out: TerminateRecommendationDetail = {}  # type: ignore[typeddict-item]
    if data.get("EstimatedMonthlySavings") is not None:
        out["estimated_monthly_savings"] = data["EstimatedMonthlySavings"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    return out
