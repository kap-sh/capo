"""Generated from Smithy shape ``com.amazonaws.billing#AdditionalChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.additional_charge

AdditionalChargeList: TypeAlias = list[
    "capo_billing.types.additional_charge.AdditionalCharge"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AdditionalChargeList:
    import capo_billing.types.additional_charge

    out: AdditionalChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_billing.types.additional_charge._deserialize_aws_json_1_0(item))
    return out
