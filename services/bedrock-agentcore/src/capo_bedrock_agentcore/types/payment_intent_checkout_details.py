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
    """The line items included in this payment intent. When present, the service requires the sum of `amount` × `quantity` across them, plus `amountBreakdown.shipping` and `amountBreakdown.tax`, minus `amountBreakdown.discount`, to equal `totalAmount`, or, for a SETUP intent whose `totalAmount` is an UPTO ceiling, not to exceed it."""
    total_amount: (
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    )
    """The total amount for this payment intent."""
    amount_breakdown: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount_breakdown.PaymentIntentAmountBreakdown"
    ]
    """The shipping, tax and discount that make up `totalAmount` alongside the line items. Optional; absent means none of them apply."""
    amount_mode: NotRequired["capo_bedrock_agentcore.types.amount_mode.AmountMode"]
    """How to interpret totalAmount. EXACT (default) charges totalAmount exactly. UPTO treats totalAmount as a ceiling for the save-and-reuse flow: off-session charges accumulate up to it, and the service rejects any charge that would take the total above it. Optional; absent means EXACT, so existing callers are unaffected."""
    return_url: NotRequired["capo_bedrock_agentcore.types.return_url.ReturnUrl"]
    """The URL to redirect to after payment selection."""
    reference_id: NotRequired["capo_bedrock_agentcore.types.reference_id.ReferenceId"]
    """The merchant's reference identifier. The service sends it to the payment provider. Optional."""
    merchant: "capo_bedrock_agentcore.types.merchant.Merchant"
    """The merchant (payee) that receives this payment. The service copies it into the Payment Mandate `payee` when the buyer confirms, so the payee is trusted server state — the agent does not supply it at authorization."""


# --- restJson1 ser/de ---
def serialize_json(value: PaymentIntentCheckoutDetails) -> dict:
    out: dict = {}
    if "line_items" in value:
        import capo_bedrock_agentcore.types.payment_line_items

        out["lineItems"] = (
            capo_bedrock_agentcore.types.payment_line_items.serialize_json(
                value["line_items"]
            )
        )
    import capo_bedrock_agentcore.types.payment_intent_amount

    out["totalAmount"] = (
        capo_bedrock_agentcore.types.payment_intent_amount.serialize_json(
            value["total_amount"]
        )
    )
    if "amount_breakdown" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount_breakdown

        out["amountBreakdown"] = (
            capo_bedrock_agentcore.types.payment_intent_amount_breakdown.serialize_json(
                value["amount_breakdown"]
            )
        )
    if "amount_mode" in value:
        import capo_bedrock_agentcore.types.amount_mode

        out["amountMode"] = capo_bedrock_agentcore.types.amount_mode.serialize_json(
            value["amount_mode"]
        )
    if "return_url" in value:
        out["returnUrl"] = value["return_url"]
    if "reference_id" in value:
        out["referenceId"] = value["reference_id"]
    import capo_bedrock_agentcore.types.merchant

    out["merchant"] = capo_bedrock_agentcore.types.merchant.serialize_json(
        value["merchant"]
    )
    return out


def deserialize_json(data: dict) -> PaymentIntentCheckoutDetails:
    out: PaymentIntentCheckoutDetails = {}  # type: ignore[typeddict-item]
    if data.get("lineItems") is not None:
        import capo_bedrock_agentcore.types.payment_line_items

        out["line_items"] = (
            capo_bedrock_agentcore.types.payment_line_items.deserialize_json(
                data["lineItems"]
            )
        )
    if data.get("totalAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["total_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.deserialize_json(
                data["totalAmount"]
            )
        )
    else:
        raise DeserializationError("PaymentIntentCheckoutDetails.total_amount required")
    if data.get("amountBreakdown") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount_breakdown

        out["amount_breakdown"] = (
            capo_bedrock_agentcore.types.payment_intent_amount_breakdown.deserialize_json(
                data["amountBreakdown"]
            )
        )
    if data.get("amountMode") is not None:
        import capo_bedrock_agentcore.types.amount_mode

        out["amount_mode"] = capo_bedrock_agentcore.types.amount_mode.deserialize_json(
            data["amountMode"]
        )
    if data.get("returnUrl") is not None:
        out["return_url"] = data["returnUrl"]
    if data.get("referenceId") is not None:
        out["reference_id"] = data["referenceId"]
    if data.get("merchant") is not None:
        import capo_bedrock_agentcore.types.merchant

        out["merchant"] = capo_bedrock_agentcore.types.merchant.deserialize_json(
            data["merchant"]
        )
    else:
        raise DeserializationError("PaymentIntentCheckoutDetails.merchant required")
    return out
