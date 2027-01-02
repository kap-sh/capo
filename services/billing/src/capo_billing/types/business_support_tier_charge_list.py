"""Generated from Smithy shape ``com.amazonaws.billing#BusinessSupportTierChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.business_support_tier_charge

BusinessSupportTierChargeList: TypeAlias = list[
    "capo_billing.types.business_support_tier_charge.BusinessSupportTierCharge"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessSupportTierChargeList:
    import capo_billing.types.business_support_tier_charge

    out: BusinessSupportTierChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.business_support_tier_charge._deserialize_aws_json_1_0(
                item
            )
        )
    return out
