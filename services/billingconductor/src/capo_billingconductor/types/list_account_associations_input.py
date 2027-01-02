"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListAccountAssociationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_period
    import capo_billingconductor.types.list_account_associations_filter
    import capo_billingconductor.types.token


class ListAccountAssociationsInput(TypedDict, closed=True):
    billing_period: NotRequired[
        "capo_billingconductor.types.billing_period.BillingPeriod"
    ]
    """<p> The preferred billing period to get account associations. </p>"""
    filters: NotRequired[
        "capo_billingconductor.types.list_account_associations_filter.ListAccountAssociationsFilter"
    ]
    """<p>The filter on the account ID of the linked account, or any of the following:</p> <p> <code>MONITORED</code>: linked accounts that are associated to billing groups.</p> <p> <code>UNMONITORED</code>: linked accounts that aren't associated to billing groups.</p> <p> <code>Billing Group Arn</code>: linked accounts that are associated to the provided billing group Arn. </p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p> The pagination token that's used on subsequent calls to retrieve accounts. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAccountAssociationsInput) -> dict:
    out: dict = {}
    if "billing_period" in value:
        out["BillingPeriod"] = value["billing_period"]
    if "filters" in value:
        import capo_billingconductor.types.list_account_associations_filter

        out["Filters"] = (
            capo_billingconductor.types.list_account_associations_filter._serialize_json(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
