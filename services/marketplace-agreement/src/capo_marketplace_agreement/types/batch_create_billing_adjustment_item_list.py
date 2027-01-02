"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BatchCreateBillingAdjustmentItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_item

BatchCreateBillingAdjustmentItemList: TypeAlias = list[
    "capo_marketplace_agreement.types.batch_create_billing_adjustment_item.BatchCreateBillingAdjustmentItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchCreateBillingAdjustmentItemList:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_item

    out: BatchCreateBillingAdjustmentItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.batch_create_billing_adjustment_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchCreateBillingAdjustmentItemList:
    import capo_marketplace_agreement.types.batch_create_billing_adjustment_item

    out: BatchCreateBillingAdjustmentItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.batch_create_billing_adjustment_item._deserialize_cbor(
                item
            )
        )
    return out
