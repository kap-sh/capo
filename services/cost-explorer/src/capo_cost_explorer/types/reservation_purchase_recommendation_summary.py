"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationPurchaseRecommendationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class ReservationPurchaseRecommendationSummary(TypedDict, closed=True):
    total_estimated_monthly_savings_amount: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The total amount that Amazon Web Services estimates that this recommendation could save you in a month.</p>"""
    total_estimated_monthly_savings_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The total amount that Amazon Web Services estimates that this recommendation could save you in a month, as a percentage of your costs.</p>"""
    currency_code: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The currency code used for this recommendation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationPurchaseRecommendationSummary:
    out: ReservationPurchaseRecommendationSummary = {}  # type: ignore[typeddict-item]
    if data.get("TotalEstimatedMonthlySavingsAmount") is not None:
        out["total_estimated_monthly_savings_amount"] = data[
            "TotalEstimatedMonthlySavingsAmount"
        ]
    if data.get("TotalEstimatedMonthlySavingsPercentage") is not None:
        out["total_estimated_monthly_savings_percentage"] = data[
            "TotalEstimatedMonthlySavingsPercentage"
        ]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    return out
