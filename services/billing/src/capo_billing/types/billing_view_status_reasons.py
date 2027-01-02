"""Generated from Smithy shape ``com.amazonaws.billing#BillingViewStatusReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.billing_view_status_reason

BillingViewStatusReasons: TypeAlias = list[
    "capo_billing.types.billing_view_status_reason.BillingViewStatusReason"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillingViewStatusReasons:
    import capo_billing.types.billing_view_status_reason

    out: BillingViewStatusReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billing.types.billing_view_status_reason._deserialize_aws_json_1_0(
                item
            )
        )
    return out
