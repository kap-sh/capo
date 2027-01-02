"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BatchCreateBillingAdjustmentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_error

BatchCreateBillingAdjustmentErrorList: TypeAlias = list[
    "capo_marketplace_agreement.types.batch_create_billing_adjustment_error.BatchCreateBillingAdjustmentError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchCreateBillingAdjustmentErrorList:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_error

    out: BatchCreateBillingAdjustmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.batch_create_billing_adjustment_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchCreateBillingAdjustmentErrorList:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_error

    out: BatchCreateBillingAdjustmentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.batch_create_billing_adjustment_error._deserialize_cbor(
                item
            )
        )
    return out
