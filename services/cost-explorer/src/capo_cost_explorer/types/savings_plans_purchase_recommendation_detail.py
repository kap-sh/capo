"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansPurchaseRecommendationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.recommendation_detail_id
    import capo_cost_explorer.types.savings_plans_details


class SavingsPlansPurchaseRecommendationDetail(TypedDict, closed=True):
    savings_plans_details: NotRequired[
        "capo_cost_explorer.types.savings_plans_details.SavingsPlansDetails"
    ]
    """<p>Details for your recommended Savings Plans.</p>"""
    account_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The <code>AccountID</code> the recommendation is generated for.</p>"""
    upfront_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The upfront cost of the recommended Savings Plans, based on the selected payment option.</p>"""
    estimated_roi: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The estimated return on investment that's based on the recommended Savings Plans that you purchased. This is calculated as <code>estimatedSavingsAmount</code>/ <code>estimatedSPCost</code>*100.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code that Amazon Web Services used to generate the recommendations and present potential savings.</p>"""
    estimated_sp_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The cost of the recommended Savings Plans over the length of the lookback period.</p>"""
    estimated_on_demand_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The remaining On-Demand cost estimated to not be covered by the recommended Savings Plans, over the length of the lookback period.</p>"""
    estimated_on_demand_cost_with_current_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p> The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time period and the Savings Plans you own. </p>"""
    estimated_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings amount that's based on the recommended Savings Plans over the length of the lookback period.</p>"""
    estimated_savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback period.</p>"""
    hourly_commitment_to_purchase: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The recommended hourly commitment level for the Savings Plans type and the configuration that's based on the usage during the lookback period.</p>"""
    estimated_average_utilization: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated utilization of the recommended Savings Plans.</p>"""
    estimated_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated monthly savings amount based on the recommended Savings Plans.</p>"""
    current_minimum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    current_maximum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The highest value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    current_average_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The average value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    recommendation_detail_id: NotRequired[
        "capo_cost_explorer.types.recommendation_detail_id.RecommendationDetailId"
    ]
    """<p>Contains detailed information about a specific Savings Plan recommendation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansPurchaseRecommendationDetail:
    out: SavingsPlansPurchaseRecommendationDetail = {}  # type: ignore[typeddict-item]
    if data.get("SavingsPlansDetails") is not None:
        import capo_cost_explorer.types.savings_plans_details

        out["savings_plans_details"] = (
            capo_cost_explorer.types.savings_plans_details._deserialize_aws_json_1_1(
                data["SavingsPlansDetails"]
            )
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("UpfrontCost") is not None:
        out["upfront_cost"] = data["UpfrontCost"]
    if data.get("EstimatedROI") is not None:
        out["estimated_roi"] = data["EstimatedROI"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("EstimatedSPCost") is not None:
        out["estimated_sp_cost"] = data["EstimatedSPCost"]
    if data.get("EstimatedOnDemandCost") is not None:
        out["estimated_on_demand_cost"] = data["EstimatedOnDemandCost"]
    if data.get("EstimatedOnDemandCostWithCurrentCommitment") is not None:
        out["estimated_on_demand_cost_with_current_commitment"] = data[
            "EstimatedOnDemandCostWithCurrentCommitment"
        ]
    if data.get("EstimatedSavingsAmount") is not None:
        out["estimated_savings_amount"] = data["EstimatedSavingsAmount"]
    if data.get("EstimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = data["EstimatedSavingsPercentage"]
    if data.get("HourlyCommitmentToPurchase") is not None:
        out["hourly_commitment_to_purchase"] = data["HourlyCommitmentToPurchase"]
    if data.get("EstimatedAverageUtilization") is not None:
        out["estimated_average_utilization"] = data["EstimatedAverageUtilization"]
    if data.get("EstimatedMonthlySavingsAmount") is not None:
        out["estimated_monthly_savings_amount"] = data["EstimatedMonthlySavingsAmount"]
    if data.get("CurrentMinimumHourlyOnDemandSpend") is not None:
        out["current_minimum_hourly_on_demand_spend"] = data[
            "CurrentMinimumHourlyOnDemandSpend"
        ]
    if data.get("CurrentMaximumHourlyOnDemandSpend") is not None:
        out["current_maximum_hourly_on_demand_spend"] = data[
            "CurrentMaximumHourlyOnDemandSpend"
        ]
    if data.get("CurrentAverageHourlyOnDemandSpend") is not None:
        out["current_average_hourly_on_demand_spend"] = data[
            "CurrentAverageHourlyOnDemandSpend"
        ]
    if data.get("RecommendationDetailId") is not None:
        out["recommendation_detail_id"] = data["RecommendationDetailId"]
    return out
