"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PaymentRequestApprovalStrategyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

PaymentRequestApprovalStrategyList: TypeAlias = list[
    "capo_marketplace_agreement.types.payment_request_approval_strategy.PaymentRequestApprovalStrategy"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PaymentRequestApprovalStrategyList:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: PaymentRequestApprovalStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PaymentRequestApprovalStrategyList:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: PaymentRequestApprovalStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy._deserialize_cbor(
                item
            )
        )
    return out
