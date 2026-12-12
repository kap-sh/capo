"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#VariablePaymentRequestApprovalStrategy``."""

from typing import Literal, TypeAlias, cast

"""<p>The approval strategy for payment requests that the seller submits under a variable payment term. This field has one of the following values:</p> <dl> <dt>AUTO_APPROVE_ON_CREATION</dt> <dd> <p>The payment request is approved when the seller submits it. You don't need to take any action.</p> </dd> <dt>AUTO_APPROVE_ON_EXPIRATION</dt> <dd> <p>The payment request is approved automatically if you don't approve or reject it before the approval period ends.</p> </dd> <dt>WAIT_FOR_APPROVAL</dt> <dd> <p>The payment request is charged only after you approve it.</p> </dd> </dl>"""
VariablePaymentRequestApprovalStrategy: TypeAlias = Literal[
    "AUTO_APPROVE_ON_CREATION",
    "AUTO_APPROVE_ON_EXPIRATION",
    "WAIT_FOR_APPROVAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: VariablePaymentRequestApprovalStrategy) -> str:
    return value


def deserialize_json(data: str) -> VariablePaymentRequestApprovalStrategy:
    return cast(VariablePaymentRequestApprovalStrategy, data)
