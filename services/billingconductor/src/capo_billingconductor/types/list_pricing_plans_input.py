"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListPricingPlansInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_period
    import capo_billingconductor.types.list_pricing_plans_filter
    import capo_billingconductor.types.max_pricing_plan_results
    import capo_billingconductor.types.token


class ListPricingPlansInput(TypedDict, closed=True):
    billing_period: NotRequired[
        "capo_billingconductor.types.billing_period.BillingPeriod"
    ]
    """<p>The preferred billing period to get pricing plan. </p>"""
    filters: NotRequired[
        "capo_billingconductor.types.list_pricing_plans_filter.ListPricingPlansFilter"
    ]
    """<p>A <code>ListPricingPlansFilter</code> that specifies the Amazon Resource Name (ARNs) of pricing plans to retrieve pricing plans information.</p>"""
    max_results: NotRequired[
        "capo_billingconductor.types.max_pricing_plan_results.MaxPricingPlanResults"
    ]
    """<p>The maximum number of pricing plans to retrieve.</p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p>The pagination token that's used on subsequent call to get pricing plans. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPricingPlansInput) -> dict:
    out: dict = {}
    if "billing_period" in value:
        out["BillingPeriod"] = value["billing_period"]
    if "filters" in value:
        import capo_billingconductor.types.list_pricing_plans_filter

        out["Filters"] = (
            capo_billingconductor.types.list_pricing_plans_filter._serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
