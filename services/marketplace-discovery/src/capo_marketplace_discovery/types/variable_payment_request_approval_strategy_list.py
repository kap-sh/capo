"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#VariablePaymentRequestApprovalStrategyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.variable_payment_request_approval_strategy

VariablePaymentRequestApprovalStrategyList: TypeAlias = list[
    "capo_marketplace_discovery.types.variable_payment_request_approval_strategy.VariablePaymentRequestApprovalStrategy"
]


# --- restJson1 ser/de ---
def serialize_json(value: VariablePaymentRequestApprovalStrategyList) -> list:
    import capo_marketplace_discovery.types.variable_payment_request_approval_strategy

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_discovery.types.variable_payment_request_approval_strategy.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> VariablePaymentRequestApprovalStrategyList:
    import capo_marketplace_discovery.types.variable_payment_request_approval_strategy

    out: VariablePaymentRequestApprovalStrategyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.variable_payment_request_approval_strategy.deserialize_json(
                item
            )
        )
    return out
