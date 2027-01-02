"""Generated from Smithy shape ``com.amazonaws.billing#LinkedAccountChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.linked_account_charge

LinkedAccountChargeList: TypeAlias = list[
    "capo_billing.types.linked_account_charge.LinkedAccountCharge"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LinkedAccountChargeList:
    import capo_billing.types.linked_account_charge

    out: LinkedAccountChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.linked_account_charge._deserialize_aws_json_1_0(item)
        )
    return out
