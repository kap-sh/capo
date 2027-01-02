"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentAmountBreakdown``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_intent_amount


class PaymentIntentAmountBreakdown(TypedDict, closed=True):
    shipping: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The shipping charge for the order.</p>"""
    tax: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The tax charged on the order.</p>"""
    discount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The discount applied to the order, as a positive amount that is subtracted from the total.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentIntentAmountBreakdown) -> dict:
    out: dict = {}
    if "shipping" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["shipping"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._serialize_json(
                value["shipping"]
            )
        )
    if "tax" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["tax"] = capo_bedrock_agentcore.types.payment_intent_amount._serialize_json(
            value["tax"]
        )
    if "discount" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["discount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._serialize_json(
                value["discount"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PaymentIntentAmountBreakdown:
    out: PaymentIntentAmountBreakdown = {}  # type: ignore[typeddict-item]
    if data.get("shipping") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["shipping"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._deserialize_json(
                data["shipping"]
            )
        )
    if data.get("tax") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["tax"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._deserialize_json(
                data["tax"]
            )
        )
    if data.get("discount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["discount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._deserialize_json(
                data["discount"]
            )
        )
    return out
