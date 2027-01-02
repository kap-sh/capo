"""Generated from Smithy shape ``com.amazonaws.billingconductor#CustomLineItemBillingPeriodRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_period


class CustomLineItemBillingPeriodRange(TypedDict, closed=True):
    inclusive_start_billing_period: (
        "capo_billingconductor.types.billing_period.BillingPeriod"
    )
    """<p>The inclusive start billing period that defines a billing period range where a custom line is applied.</p>"""
    exclusive_end_billing_period: NotRequired[
        "capo_billingconductor.types.billing_period.BillingPeriod"
    ]
    """<p>The inclusive end billing period that defines a billing period range where a custom line is applied.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLineItemBillingPeriodRange) -> dict:
    out: dict = {}
    out["InclusiveStartBillingPeriod"] = value["inclusive_start_billing_period"]
    if "exclusive_end_billing_period" in value:
        out["ExclusiveEndBillingPeriod"] = value["exclusive_end_billing_period"]
    return out
