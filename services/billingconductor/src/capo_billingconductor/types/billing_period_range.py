"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingPeriodRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_period


class BillingPeriodRange(TypedDict, closed=True):
    inclusive_start_billing_period: (
        "capo_billingconductor.types.billing_period.BillingPeriod"
    )
    """<p>The inclusive start billing period that defines a billing period range for the margin summary.</p>"""
    exclusive_end_billing_period: (
        "capo_billingconductor.types.billing_period.BillingPeriod"
    )
    """<p>The exclusive end billing period that defines a billing period range for the margin summary. For example, if you choose a billing period that starts in October 2023 and ends in December 2023, the margin summary will only include data from October 2023 and November 2023.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BillingPeriodRange) -> dict:
    out: dict = {}
    out["InclusiveStartBillingPeriod"] = value["inclusive_start_billing_period"]
    out["ExclusiveEndBillingPeriod"] = value["exclusive_end_billing_period"]
    return out
