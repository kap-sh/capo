"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntentCheckoutDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.amount_mode
    import capo_bedrock_agentcore.types.merchant
    import capo_bedrock_agentcore.types.payment_intent_amount
    import capo_bedrock_agentcore.types.payment_intent_amount_breakdown
    import capo_bedrock_agentcore.types.payment_line_items
    import capo_bedrock_agentcore.types.reference_id
    import capo_bedrock_agentcore.types.return_url


class PaymentIntentCheckoutDetails(TypedDict, closed=True):
    line_items: NotRequired[
        "capo_bedrock_agentcore.types.payment_line_items.PaymentLineItems"
    ]
    """<p>The line items in this payment intent. When you provide line items, the sum of <code>amount</code> × <code>quantity</code> across them, plus <code>amountBreakdown.shipping</code> and <code>amountBreakdown.tax</code>, minus <code>amountBreakdown.discount</code>, must equal <code>totalAmount</code>. For a payment intent that uses the <code>UPTO</code> amount mode, where <code>totalAmount</code> is a maximum, the sum must not exceed it.</p>"""
    total_amount: (
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    )
    """<p>The total amount of this payment intent.</p>"""
    amount_breakdown: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount_breakdown.PaymentIntentAmountBreakdown"
    ]
    """<p>The shipping, tax, and discount that make up <code>totalAmount</code> together with the line items. If you omit it, none of them apply.</p>"""
    amount_mode: NotRequired["capo_bedrock_agentcore.types.amount_mode.AmountMode"]
    """<p>How the service interprets <code>totalAmount</code>. If you omit it, the default is <code>EXACT</code>. Valid values:</p> <ul> <li> <p> <code>EXACT</code> - Charges exactly the total amount. This is the default, for a purchase that the buyer completes now.</p> </li> <li> <p> <code>UPTO</code> - Treats the total amount as a maximum. Off-session charges can add up to this amount, and the service rejects any charge that would take the total above it. Use it with the <code>SETUP</code> capture strategy.</p> </li> </ul>"""
    return_url: NotRequired["capo_bedrock_agentcore.types.return_url.ReturnUrl"]
    """<p>The URL to redirect the buyer to after they select a payment method.</p>"""
    reference_id: NotRequired["capo_bedrock_agentcore.types.reference_id.ReferenceId"]
    """<p>Your reference for this payment intent, such as an order number. The service sends it to the payment provider.</p>"""
    merchant: "capo_bedrock_agentcore.types.merchant.Merchant"
    """<p>The merchant (payee) that receives this payment. The service records the merchant when the buyer approves the payment intent, so the agent doesn't provide it at authorization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentIntentCheckoutDetails) -> dict:
    out: dict = {}
    if "line_items" in value:
        import capo_bedrock_agentcore.types.payment_line_items

        out["lineItems"] = (
            capo_bedrock_agentcore.types.payment_line_items._serialize_json(
                value["line_items"]
            )
        )
    import capo_bedrock_agentcore.types.payment_intent_amount

    out["totalAmount"] = (
        capo_bedrock_agentcore.types.payment_intent_amount._serialize_json(
            value["total_amount"]
        )
    )
    if "amount_breakdown" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount_breakdown

        out["amountBreakdown"] = (
            capo_bedrock_agentcore.types.payment_intent_amount_breakdown._serialize_json(
                value["amount_breakdown"]
            )
        )
    if "amount_mode" in value:
        import capo_bedrock_agentcore.types.amount_mode

        out["amountMode"] = capo_bedrock_agentcore.types.amount_mode._serialize_json(
            value["amount_mode"]
        )
    if "return_url" in value:
        out["returnUrl"] = value["return_url"]
    if "reference_id" in value:
        out["referenceId"] = value["reference_id"]
    import capo_bedrock_agentcore.types.merchant

    out["merchant"] = capo_bedrock_agentcore.types.merchant._serialize_json(
        value["merchant"]
    )
    return out


def _deserialize_json(data: dict) -> PaymentIntentCheckoutDetails:
    out: PaymentIntentCheckoutDetails = {}  # type: ignore[typeddict-item]
    if data.get("lineItems") is not None:
        import capo_bedrock_agentcore.types.payment_line_items

        out["line_items"] = (
            capo_bedrock_agentcore.types.payment_line_items._deserialize_json(
                data["lineItems"]
            )
        )
    if data.get("totalAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["total_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount._deserialize_json(
                data["totalAmount"]
            )
        )
    else:
        raise DeserializationError("PaymentIntentCheckoutDetails.total_amount required")
    if data.get("amountBreakdown") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount_breakdown

        out["amount_breakdown"] = (
            capo_bedrock_agentcore.types.payment_intent_amount_breakdown._deserialize_json(
                data["amountBreakdown"]
            )
        )
    if data.get("amountMode") is not None:
        import capo_bedrock_agentcore.types.amount_mode

        out["amount_mode"] = capo_bedrock_agentcore.types.amount_mode._deserialize_json(
            data["amountMode"]
        )
    if data.get("returnUrl") is not None:
        out["return_url"] = data["returnUrl"]
    if data.get("referenceId") is not None:
        out["reference_id"] = data["referenceId"]
    if data.get("merchant") is not None:
        import capo_bedrock_agentcore.types.merchant

        out["merchant"] = capo_bedrock_agentcore.types.merchant._deserialize_json(
            data["merchant"]
        )
    else:
        raise DeserializationError("PaymentIntentCheckoutDetails.merchant required")
    return out
