"""Generated from Smithy shape ``com.amazonaws.costexplorer#RightsizingRecommendationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class RightsizingRecommendationSummary(TypedDict, closed=True):
    total_recommendation_count: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The total number of instance recommendations.</p>"""
    estimated_total_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated total savings resulting from modifications, on a monthly basis.</p>"""
    savings_currency_code: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The currency code that Amazon Web Services used to calculate the savings.</p>"""
    savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p> The savings percentage based on the recommended modifications. It's relative to the total On-Demand costs that are associated with these instances.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RightsizingRecommendationSummary:
    out: RightsizingRecommendationSummary = {}  # type: ignore[typeddict-item]
    if data.get("TotalRecommendationCount") is not None:
        out["total_recommendation_count"] = data["TotalRecommendationCount"]
    if data.get("EstimatedTotalMonthlySavingsAmount") is not None:
        out["estimated_total_monthly_savings_amount"] = data[
            "EstimatedTotalMonthlySavingsAmount"
        ]
    if data.get("SavingsCurrencyCode") is not None:
        out["savings_currency_code"] = data["SavingsCurrencyCode"]
    if data.get("SavingsPercentage") is not None:
        out["savings_percentage"] = data["SavingsPercentage"]
    return out
