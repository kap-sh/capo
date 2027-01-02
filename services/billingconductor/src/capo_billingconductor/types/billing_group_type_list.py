"""Generated from Smithy shape ``com.amazonaws.billingconductor#BillingGroupTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_group_type

BillingGroupTypeList: TypeAlias = list[
    "capo_billingconductor.types.billing_group_type.BillingGroupType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BillingGroupTypeList) -> list:
    import capo_billingconductor.types.billing_group_type

    out: list = []
    for item in value:
        out.append(capo_billingconductor.types.billing_group_type._serialize_json(item))
    return out
