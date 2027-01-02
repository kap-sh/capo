"""Generated from Smithy shape ``com.amazonaws.billing#BusinessSupportAccountChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.business_support_account_charge

BusinessSupportAccountChargeList: TypeAlias = list[
    "capo_billing.types.business_support_account_charge.BusinessSupportAccountCharge"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessSupportAccountChargeList:
    import capo_billing.types.business_support_account_charge

    out: BusinessSupportAccountChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.business_support_account_charge._deserialize_aws_json_1_0(
                item
            )
        )
    return out
