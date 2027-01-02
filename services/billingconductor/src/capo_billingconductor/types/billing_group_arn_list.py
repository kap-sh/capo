"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingGroupArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_arn

BillingGroupArnList: TypeAlias = list[
    "capo_billingconductor.types.billing_group_arn.BillingGroupArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BillingGroupArnList) -> list:
    return list(value)
