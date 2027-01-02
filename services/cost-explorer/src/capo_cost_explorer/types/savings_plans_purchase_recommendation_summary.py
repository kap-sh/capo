"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansPurchaseRecommendationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class SavingsPlansPurchaseRecommendationSummary(TypedDict, closed=True):
    estimated_roi: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The estimated return on investment that's based on the recommended Savings Plans and estimated savings.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code that Amazon Web Services used to generate the recommendations and present potential savings.</p>"""
    estimated_total_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated total cost of the usage after purchasing the recommended Savings Plans. This is a sum of the cost of Savings Plans during this term, and the remaining On-Demand usage.</p>"""
    current_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The current total on demand spend of the applicable usage types over the lookback period.</p>"""
    estimated_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated total savings over the lookback period, based on the purchase of the recommended Savings Plans.</p>"""
    total_recommendation_count: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The aggregate number of Savings Plans recommendations that exist for your account.</p>"""
    daily_commitment_to_purchase: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The recommended Savings Plans cost on a daily (24 hourly) basis.</p>"""
    hourly_commitment_to_purchase: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The recommended hourly commitment that's based on the recommendation parameters.</p>"""
    estimated_savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings relative to the total cost of On-Demand usage, over the lookback period. This is calculated as <code>estimatedSavingsAmount</code>/ <code>CurrentOnDemandSpend</code>*100.</p>"""
    estimated_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated monthly savings amount that's based on the recommended Savings Plans purchase.</p>"""
    estimated_on_demand_cost_with_current_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated On-Demand costs you expect with no additional commitment. It's based on your usage of the selected time period and the Savings Plans you own. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansPurchaseRecommendationSummary:
    out: SavingsPlansPurchaseRecommendationSummary = {}  # type: ignore[typeddict-item]
    if data.get("EstimatedROI") is not None:
        out["estimated_roi"] = data["EstimatedROI"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("EstimatedTotalCost") is not None:
        out["estimated_total_cost"] = data["EstimatedTotalCost"]
    if data.get("CurrentOnDemandSpend") is not None:
        out["current_on_demand_spend"] = data["CurrentOnDemandSpend"]
    if data.get("EstimatedSavingsAmount") is not None:
        out["estimated_savings_amount"] = data["EstimatedSavingsAmount"]
    if data.get("TotalRecommendationCount") is not None:
        out["total_recommendation_count"] = data["TotalRecommendationCount"]
    if data.get("DailyCommitmentToPurchase") is not None:
        out["daily_commitment_to_purchase"] = data["DailyCommitmentToPurchase"]
    if data.get("HourlyCommitmentToPurchase") is not None:
        out["hourly_commitment_to_purchase"] = data["HourlyCommitmentToPurchase"]
    if data.get("EstimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = data["EstimatedSavingsPercentage"]
    if data.get("EstimatedMonthlySavingsAmount") is not None:
        out["estimated_monthly_savings_amount"] = data["EstimatedMonthlySavingsAmount"]
    if data.get("EstimatedOnDemandCostWithCurrentCommitment") is not None:
        out["estimated_on_demand_cost_with_current_commitment"] = data[
            "EstimatedOnDemandCostWithCurrentCommitment"
        ]
    return out
