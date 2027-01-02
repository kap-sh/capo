"""Generated from Smithy shape ``com.amazonaws.billing#BillingViewSourceViewsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.billing_view_arn

BillingViewSourceViewsList: TypeAlias = list[
    "capo_billing.types.billing_view_arn.BillingViewArn"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BillingViewSourceViewsList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> BillingViewSourceViewsList:
    return [item for item in data if item is not None]
