"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentLineItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_intent_amount
    import capo_bedrock_agentcore.types.sku


class PaymentLineItem(TypedDict, closed=True):
    sku: "capo_bedrock_agentcore.types.sku.Sku"
    """<p>The SKU of this line item.</p>"""
    quantity: "int"
    """<p>The quantity of this line item. Must be at least 1.</p>"""
    amount: "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    """<p>The unit price of one item. The line total is <code>amount</code> × <code>quantity</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentLineItem) -> dict:
    out: dict = {}
    out["sku"] = value["sku"]
    out["quantity"] = value["quantity"]
    import capo_bedrock_agentcore.types.payment_intent_amount

    out["amount"] = capo_bedrock_agentcore.types.payment_intent_amount._serialize_json(
        value["amount"]
    )
    return out


def _deserialize_json(data: dict) -> PaymentLineItem:
    out: PaymentLineItem = {}  # type: ignore[typeddict-item]
    if data.get("sku") is not None:
        out["sku"] = data["sku"]
    else:
        out["sku"] = ""
    if data.get("quantity") is not None:
        out["quantity"] = data["quantity"]
    else:
        out["quantity"] = 0
    if data.get("amount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._deserialize_json(
                data["amount"]
            )
        )
    else:
        raise DeserializationError("PaymentLineItem.amount required")
    return out
