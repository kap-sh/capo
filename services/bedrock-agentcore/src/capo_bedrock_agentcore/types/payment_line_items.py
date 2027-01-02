"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentLineItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_line_item

PaymentLineItems: TypeAlias = list[
    "capo_bedrock_agentcore.types.payment_line_item.PaymentLineItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentLineItems) -> list:
    import capo_bedrock_agentcore.types.payment_line_item

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.payment_line_item._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PaymentLineItems:
    import capo_bedrock_agentcore.types.payment_line_item

    out: PaymentLineItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.payment_line_item._deserialize_json(item)
        )
    return out
