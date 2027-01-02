"""Generated from Smithy shape ``com.amazonaws.costexplorer#RecommendationDetailData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.account_scope
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.lookback_period_in_days
    import capo_cost_explorer.types.metrics_over_lookback_period
    import capo_cost_explorer.types.payment_option
    import capo_cost_explorer.types.supported_savings_plans_type
    import capo_cost_explorer.types.term_in_years
    import capo_cost_explorer.types.zoned_date_time


class RecommendationDetailData(TypedDict, closed=True):
    account_scope: NotRequired["capo_cost_explorer.types.account_scope.AccountScope"]
    """<p>The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to PAYER. If the value is LINKED, recommendations are calculated for individual member accounts only.</p>"""
    lookback_period_in_days: NotRequired[
        "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays"
    ]
    """<p>How many days of previous usage that Amazon Web Services considers when making this recommendation.</p>"""
    savings_plans_type: NotRequired[
        "capo_cost_explorer.types.supported_savings_plans_type.SupportedSavingsPlansType"
    ]
    """<p>The requested Savings Plan recommendation type.</p>"""
    term_in_years: NotRequired["capo_cost_explorer.types.term_in_years.TermInYears"]
    """<p>The term of the commitment in years.</p>"""
    payment_option: NotRequired["capo_cost_explorer.types.payment_option.PaymentOption"]
    """<p>The payment option for the commitment (for example, All Upfront or No Upfront).</p>"""
    account_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The AccountID that the recommendation is generated for.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code that Amazon Web Services used to generate the recommendation and present potential savings.</p>"""
    instance_family: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The instance family of the recommended Savings Plan.</p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The region the recommendation is generated for.</p>"""
    offering_id: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The unique ID that's used to distinguish Savings Plans from one another.</p>"""
    generation_timestamp: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    latest_usage_timestamp: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    current_average_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The average value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    current_maximum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The highest value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    current_minimum_hourly_on_demand_spend: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type.</p>"""
    estimated_average_utilization: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated utilization of the recommended Savings Plan.</p>"""
    estimated_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated monthly savings amount based on the recommended Savings Plan.</p>"""
    estimated_on_demand_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the lookback period.</p>"""
    estimated_on_demand_cost_with_current_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time period and the Savings Plan you own.</p>"""
    estimated_roi: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The estimated return on investment that's based on the recommended Savings Plan that you purchased. This is calculated as estimatedSavingsAmount/estimatedSPCost*100.</p>"""
    estimated_sp_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The cost of the recommended Savings Plan over the length of the lookback period.</p>"""
    estimated_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings amount that's based on the recommended Savings Plan over the length of the lookback period.</p>"""
    estimated_savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback period.</p>"""
    existing_hourly_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The existing hourly commitment for the Savings Plan type.</p>"""
    hourly_commitment_to_purchase: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The recommended hourly commitment level for the Savings Plan type and the configuration that's based on the usage during the lookback period.</p>"""
    upfront_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The upfront cost of the recommended Savings Plan, based on the selected payment option.</p>"""
    current_average_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The average value of hourly coverage over the lookback period.</p>"""
    estimated_average_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated coverage of the recommended Savings Plan.</p>"""
    metrics_over_lookback_period: NotRequired[
        "capo_cost_explorer.types.metrics_over_lookback_period.MetricsOverLookbackPeriod"
    ]
    """<p>The related hourly cost, coverage, and utilization metrics over the lookback period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecommendationDetailData:
    out: RecommendationDetailData = {}  # type: ignore[typeddict-item]
    if data.get("AccountScope") is not None:
        import capo_cost_explorer.types.account_scope

        out["account_scope"] = (
            capo_cost_explorer.types.account_scope._deserialize_aws_json_1_1(
                data["AccountScope"]
            )
        )
    if data.get("LookbackPeriodInDays") is not None:
        import capo_cost_explorer.types.lookback_period_in_days

        out["lookback_period_in_days"] = (
            capo_cost_explorer.types.lookback_period_in_days._deserialize_aws_json_1_1(
                data["LookbackPeriodInDays"]
            )
        )
    if data.get("SavingsPlansType") is not None:
        import capo_cost_explorer.types.supported_savings_plans_type

        out["savings_plans_type"] = (
            capo_cost_explorer.types.supported_savings_plans_type._deserialize_aws_json_1_1(
                data["SavingsPlansType"]
            )
        )
    if data.get("TermInYears") is not None:
        import capo_cost_explorer.types.term_in_years

        out["term_in_years"] = (
            capo_cost_explorer.types.term_in_years._deserialize_aws_json_1_1(
                data["TermInYears"]
            )
        )
    if data.get("PaymentOption") is not None:
        import capo_cost_explorer.types.payment_option

        out["payment_option"] = (
            capo_cost_explorer.types.payment_option._deserialize_aws_json_1_1(
                data["PaymentOption"]
            )
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    if data.get("InstanceFamily") is not None:
        out["instance_family"] = data["InstanceFamily"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("OfferingId") is not None:
        out["offering_id"] = data["OfferingId"]
    if data.get("GenerationTimestamp") is not None:
        out["generation_timestamp"] = data["GenerationTimestamp"]
    if data.get("LatestUsageTimestamp") is not None:
        out["latest_usage_timestamp"] = data["LatestUsageTimestamp"]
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
    if data.get("EstimatedSPCost") is not None:
        out["estimated_sp_cost"] = data["EstimatedSPCost"]
    if data.get("EstimatedSavingsAmount") is not None:
        out["estimated_savings_amount"] = data["EstimatedSavingsAmount"]
    if data.get("EstimatedSavingsPercentage") is not None:
        out["estimated_savings_percentage"] = data["EstimatedSavingsPercentage"]
    if data.get("ExistingHourlyCommitment") is not None:
        out["existing_hourly_commitment"] = data["ExistingHourlyCommitment"]
    if data.get("HourlyCommitmentToPurchase") is not None:
        out["hourly_commitment_to_purchase"] = data["HourlyCommitmentToPurchase"]
    if data.get("UpfrontCost") is not None:
        out["upfront_cost"] = data["UpfrontCost"]
    if data.get("CurrentAverageCoverage") is not None:
        out["current_average_coverage"] = data["CurrentAverageCoverage"]
    if data.get("EstimatedAverageCoverage") is not None:
        out["estimated_average_coverage"] = data["EstimatedAverageCoverage"]
    if data.get("MetricsOverLookbackPeriod") is not None:
        import capo_cost_explorer.types.metrics_over_lookback_period

        out["metrics_over_lookback_period"] = (
            capo_cost_explorer.types.metrics_over_lookback_period._deserialize_aws_json_1_1(
                data["MetricsOverLookbackPeriod"]
            )
        )
    return out
