"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BillingAdjustmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.billing_adjustment_summary

BillingAdjustmentSummaryList: TypeAlias = list[
    "capo_marketplace_agreement.types.billing_adjustment_summary.BillingAdjustmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillingAdjustmentSummaryList:
    import capo_marketplace_agreement.types.billing_adjustment_summary

    out: BillingAdjustmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.billing_adjustment_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BillingAdjustmentSummaryList:
    import capo_marketplace_agreement.types.billing_adjustment_summary

    out: BillingAdjustmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.billing_adjustment_summary._deserialize_cbor(
                item
            )
        )
    return out
