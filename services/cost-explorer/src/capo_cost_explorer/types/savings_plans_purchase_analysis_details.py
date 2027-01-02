"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansPurchaseAnalysisDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.metrics_over_lookback_period


class SavingsPlansPurchaseAnalysisDetails(TypedDict, closed=True):
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code used for the analysis.</p>"""
    lookback_period_in_hours: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The lookback period in hours that's used to generate the analysis.</p>"""
    current_average_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The average value of hourly coverage over the lookback period.</p>"""
    current_average_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The average value of hourly On-Demand spend over the lookback period.</p>"""
    current_maximum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The highest value of hourly On-Demand spend over the lookback period.</p>"""
    current_minimum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The lowest value of hourly On-Demand spend over the lookback period.</p>"""
    current_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The current total On-Demand spend over the lookback period.</p>"""
    existing_hourly_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The existing hourly commitment for the Savings Plan type.</p>"""
    hourly_commitment_to_purchase: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The recommended or custom hourly commitment.</p>"""
    estimated_average_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated coverage of the Savings Plan.</p>"""
    estimated_average_utilization: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated utilization of the Savings Plan.</p>"""
    estimated_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated monthly savings amount based on the Savings Plan.</p>"""
    estimated_on_demand_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The remaining On-Demand cost estimated to not be covered by the Savings Plan over the length of the lookback period.</p>"""
    estimated_on_demand_cost_with_current_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated On-Demand cost you expect with no additional commitment based on your usage of the selected time period and the Savings Plan you own.</p>"""
    estimated_roi: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The estimated return on investment that's based on the Savings Plan and estimated savings. This is calculated as estimatedSavingsAmount/estimatedSPCost*100.</p>"""
    estimated_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings amount that's based on the Savings Plan over the length of the lookback period.</p>"""
    estimated_savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings percentage relative to the total cost over the cost calculation lookback period.</p>"""
    estimated_commitment_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated cost of the Savings Plan over the length of the lookback period.</p>"""
    latest_usage_timestamp: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The date and time of the last hour that went into the analysis.</p>"""
    upfront_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The upfront cost of the Savings Plan based on the selected payment option.</p>"""
    additional_metadata: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>Additional metadata that might be applicable to the commitment.</p>"""
    metrics_over_lookback_period: NotRequired[
        "capo_cost_explorer.types.metrics_over_lookback_period.MetricsOverLookbackPeriod"
    ]
    """<p>The related hourly cost, coverage, and utilization metrics over the lookback period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansPurchaseAnalysisDetails:
    out: SavingsPlansPurchaseAnalysisDetails = {}  # type: ignore[typeddict-item]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("LookbackPeriodInHours") is not None:
        out["lookback_period_in_hours"] = data["LookbackPeriodInHours"]
    if data.get("CurrentAverageCoverage") is not None:
        out["current_average_coverage"] = data["CurrentAverageCoverage"]
    if data.get("CurrentAverageHourlyOnDemandSpend") is not None:
        out["current_average_hourly_on_demand_spend"] = data[
            "CurrentAverageHourlyOnDemandSpend"
        ]
    if data.get("CurrentMaximumHourlyOnDemandSpend") is not None:
        out["current_maximum_hourly_on_demand_spend"] = data[
            "CurrentMaximumHourlyOnDemandSpend"
        ]
    if data.get("CurrentMinimumHourlyOnDemandSpend") is not None:
        out["current_minimum_hourly_on_demand_spend"] = data[
            "CurrentMinimumHourlyOnDemandSpend"
        ]
    if data.get("CurrentOnDemandSpend") is not None:
        out["current_on_demand_spend"] = data["CurrentOnDemandSpend"]
    if data.get("ExistingHourlyCommitment") is not None:
        out["existing_hourly_commitment"] = data["ExistingHourlyCommitment"]
    if data.get("HourlyCommitmentToPurchase") is not None:
        out["hourly_commitment_to_purchase"] = data["HourlyCommitmentToPurchase"]
    if data.get("EstimatedAverageCoverage") is not None:
        out["estimated_average_coverage"] = data["EstimatedAverageCoverage"]
    if data.get("EstimatedAverageUtilization") is not None:
        out["estimated_average_utilization"] = data["EstimatedAverageUtilization"]
    if data.get("EstimatedMonthlySavingsAmount") is not None:
        out["estimated_monthly_savings_amount"] = data["EstimatedMonthlySavingsAmount"]
    if data.get("EstimatedOnDemandCost") is not None:
        out["estimated_on_demand_cost"] = data["EstimatedOnDemandCost"]
    if data.get("EstimatedOnDemandCostWithCurrentCommitment") is not None:
        out["estimated_on_demand_cost_with_current_commitment"] = data[
            "EstimatedOnDemandCostWithCurrentCommitment"
        ]
    if data.get("EstimatedROI") is not None:
        out["estimated_roi"] = data["EstimatedROI"]
    if data.get("EstimatedSavingsAmount") is not None:
        out["estimated_savings_amount"] = data["EstimatedSavingsAmount"]
    if data.get("EstimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = data["EstimatedSavingsPercentage"]
    if data.get("EstimatedCommitmentCost") is not None:
        out["estimated_commitment_cost"] = data["EstimatedCommitmentCost"]
    if data.get("LatestUsageTimestamp") is not None:
        out["latest_usage_timestamp"] = data["LatestUsageTimestamp"]
    if data.get("UpfrontCost") is not None:
        out["upfront_cost"] = data["UpfrontCost"]
    if data.get("AdditionalMetadata") is not None:
        out["additional_metadata"] = data["AdditionalMetadata"]
    if data.get("MetricsOverLookbackPeriod") is not None:
        import capo_cost_explorer.types.metrics_over_lookback_period

        out["metrics_over_lookback_period"] = (
            capo_cost_explorer.types.metrics_over_lookback_period._deserialize_aws_json_1_1(
                data["MetricsOverLookbackPeriod"]
            )
        )
    return out
