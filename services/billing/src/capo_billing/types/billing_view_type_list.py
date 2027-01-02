"""Generated from Smithy shape ``com.amazonaws.billing#BillingViewTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.billing_view_type

BillingViewTypeList: TypeAlias = list[
    "capo_billing.types.billing_view_type.BillingViewType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BillingViewTypeList) -> list:
    import capo_billing.types.billing_view_type

    out: list = []
    for item in value:
        out.append(capo_billing.types.billing_view_type._serialize_aws_json_1_0(item))
    return out
