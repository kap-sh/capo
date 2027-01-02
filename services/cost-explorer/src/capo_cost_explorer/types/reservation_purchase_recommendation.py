"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationPurchaseRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.account_scope
    import capo_cost_explorer.types.lookback_period_in_days
    import capo_cost_explorer.types.payment_option
    import capo_cost_explorer.types.reservation_purchase_recommendation_details
    import capo_cost_explorer.types.reservation_purchase_recommendation_summary
    import capo_cost_explorer.types.service_specification
    import capo_cost_explorer.types.term_in_years


class ReservationPurchaseRecommendation(TypedDict, closed=True):
    account_scope: NotRequired["capo_cost_explorer.types.account_scope.AccountScope"]
    """<p>The account scope that Amazon Web Services recommends that you purchase this instance for. For example, you can purchase this reservation for an entire organization in Amazon Web Services Organizations.</p>"""
    lookback_period_in_days: NotRequired[
        "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays"
    ]
    """<p>How many days of previous usage that Amazon Web Services considers when making this recommendation.</p>"""
    term_in_years: NotRequired["capo_cost_explorer.types.term_in_years.TermInYears"]
    """<p>The term of the reservation that you want recommendations for, in years.</p>"""
    payment_option: NotRequired["capo_cost_explorer.types.payment_option.PaymentOption"]
    """<p>The payment option for the reservation (for example, <code>AllUpfront</code> or <code>NoUpfront</code>).</p>"""
    service_specification: NotRequired[
        "capo_cost_explorer.types.service_specification.ServiceSpecification"
    ]
    """<p>Hardware specifications for the service that you want recommendations for.</p>"""
    recommendation_details: NotRequired[
        "capo_cost_explorer.types.reservation_purchase_recommendation_details.ReservationPurchaseRecommendationDetails"
    ]
    """<p>Details about the recommended purchases.</p>"""
    recommendation_summary: NotRequired[
        "capo_cost_explorer.types.reservation_purchase_recommendation_summary.ReservationPurchaseRecommendationSummary"
    ]
    """<p>A summary about the recommended purchase.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationPurchaseRecommendation:
    out: ReservationPurchaseRecommendation = {}  # type: ignore[typeddict-item]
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
    if data.get("ServiceSpecification") is not None:
        import capo_cost_explorer.types.service_specification

        out["service_specification"] = (
            capo_cost_explorer.types.service_specification._deserialize_aws_json_1_1(
                data["ServiceSpecification"]
            )
        )
    if data.get("RecommendationDetails") is not None:
        import capo_cost_explorer.types.reservation_purchase_recommendation_details

        out["recommendation_details"] = (
            capo_cost_explorer.types.reservation_purchase_recommendation_details._deserialize_aws_json_1_1(
                data["RecommendationDetails"]
            )
        )
    if data.get("RecommendationSummary") is not None:
        import capo_cost_explorer.types.reservation_purchase_recommendation_summary

        out["recommendation_summary"] = (
            capo_cost_explorer.types.reservation_purchase_recommendation_summary._deserialize_aws_json_1_1(
                data["RecommendationSummary"]
            )
        )
    return out
