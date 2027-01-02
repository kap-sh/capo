"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansPurchaseRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.account_scope
    import capo_cost_explorer.types.lookback_period_in_days
    import capo_cost_explorer.types.payment_option
    import capo_cost_explorer.types.savings_plans_purchase_recommendation_detail_list
    import capo_cost_explorer.types.savings_plans_purchase_recommendation_summary
    import capo_cost_explorer.types.supported_savings_plans_type
    import capo_cost_explorer.types.term_in_years


class SavingsPlansPurchaseRecommendation(TypedDict, closed=True):
    account_scope: NotRequired["capo_cost_explorer.types.account_scope.AccountScope"]
    """<p>The account scope that you want your recommendations for. Amazon Web Services calculates recommendations that include the management account and member accounts if the value is set to <code>PAYER</code>. If the value is <code>LINKED</code>, recommendations are calculated for individual member accounts only.</p>"""
    savings_plans_type: NotRequired[
        "capo_cost_explorer.types.supported_savings_plans_type.SupportedSavingsPlansType"
    ]
    """<p>The requested Savings Plans recommendation type.</p>"""
    term_in_years: NotRequired["capo_cost_explorer.types.term_in_years.TermInYears"]
    """<p>The Savings Plans recommendation term in years. It's used to generate the recommendation.</p>"""
    payment_option: NotRequired["capo_cost_explorer.types.payment_option.PaymentOption"]
    """<p>The payment option that's used to generate the recommendation.</p>"""
    lookback_period_in_days: NotRequired[
        "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays"
    ]
    """<p>The lookback period in days that's used to generate the recommendation.</p>"""
    savings_plans_purchase_recommendation_details: NotRequired[
        "capo_cost_explorer.types.savings_plans_purchase_recommendation_detail_list.SavingsPlansPurchaseRecommendationDetailList"
    ]
    """<p>Details for the Savings Plans that we recommend that you purchase to cover existing Savings Plans eligible workloads.</p>"""
    savings_plans_purchase_recommendation_summary: NotRequired[
        "capo_cost_explorer.types.savings_plans_purchase_recommendation_summary.SavingsPlansPurchaseRecommendationSummary"
    ]
    """<p>Summary metrics for your Savings Plans Recommendations. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansPurchaseRecommendation:
    out: SavingsPlansPurchaseRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("AccountScope") is not None:
        import capo_cost_explorer.types.account_scope

        out["account_scope"] = (
            capo_cost_explorer.types.account_scope._deserialize_aws_json_1_1(
                data["AccountScope"]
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
    if data.get("LookbackPeriodInDays") is not None:
        import capo_cost_explorer.types.lookback_period_in_days

        out["lookback_period_in_days"] = (
            capo_cost_explorer.types.lookback_period_in_days._deserialize_aws_json_1_1(
                data["LookbackPeriodInDays"]
            )
        )
    if data.get("SavingsPlansPurchaseRecommendationDetails") is not None:
        import capo_cost_explorer.types.savings_plans_purchase_recommendation_detail_list

        out["savings_plans_purchase_recommendation_details"] = (
            capo_cost_explorer.types.savings_plans_purchase_recommendation_detail_list._deserialize_aws_json_1_1(
                data["SavingsPlansPurchaseRecommendationDetails"]
            )
        )
    if data.get("SavingsPlansPurchaseRecommendationSummary") is not None:
        import capo_cost_explorer.types.savings_plans_purchase_recommendation_summary

        out["savings_plans_purchase_recommendation_summary"] = (
            capo_cost_explorer.types.savings_plans_purchase_recommendation_summary._deserialize_aws_json_1_1(
                data["SavingsPlansPurchaseRecommendationSummary"]
            )
        )
    return out
