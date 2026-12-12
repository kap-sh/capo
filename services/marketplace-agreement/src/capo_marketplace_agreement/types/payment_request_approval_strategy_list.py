"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PaymentRequestApprovalStrategyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

PaymentRequestApprovalStrategyList: TypeAlias = list[
    "capo_marketplace_agreement.types.payment_request_approval_strategy.PaymentRequestApprovalStrategy"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PaymentRequestApprovalStrategyList) -> list:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> PaymentRequestApprovalStrategyList:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: PaymentRequestApprovalStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PaymentRequestApprovalStrategyList) -> list:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> PaymentRequestApprovalStrategyList:
    import capo_marketplace_agreement.types.payment_request_approval_strategy

    out: PaymentRequestApprovalStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.payment_request_approval_strategy.deserialize_cbor(
                item
            )
        )
    return out
