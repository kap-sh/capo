"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PaymentRequestSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.payment_request_summary

PaymentRequestSummaryList: TypeAlias = list[
    "capo_marketplace_agreement.types.payment_request_summary.PaymentRequestSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PaymentRequestSummaryList:
    import capo_marketplace_agreement.types.payment_request_summary

    out: PaymentRequestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PaymentRequestSummaryList:
    import capo_marketplace_agreement.types.payment_request_summary

    out: PaymentRequestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_summary._deserialize_cbor(
                item
            )
        )
    return out
