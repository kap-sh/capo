"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AuthorizePaymentIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture
    import capo_bedrock_agentcore.types.payment_intent


class AuthorizePaymentIntentResponse(TypedDict, closed=True):
    payment_intent: "capo_bedrock_agentcore.types.payment_intent.PaymentIntent"
    """<p>The updated payment intent. Its status is <code>AUTHORIZED</code> for the <code>FUTURE</code> capture strategy and <code>CAPTURED</code> for the <code>INSTANT</code> capture strategy. Its <code>partnerAuthorizationReference</code> contains the payment provider's authorization reference.</p> <p>For the <code>INSTANT</code> capture strategy, if the payment provider accepted the capture but hasn't settled it (capture status <code>CAPTURE_PENDING</code>), the payment intent stays <code>INITIATED</code>. Call <code>AuthorizePaymentIntent</code> again to refresh it.</p>"""
    capture: NotRequired["capo_bedrock_agentcore.types.capture.Capture"]
    """<p>The capture created at authorization, for the <code>INSTANT</code> capture strategy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AuthorizePaymentIntentResponse) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.payment_intent

    out["paymentIntent"] = capo_bedrock_agentcore.types.payment_intent.serialize_json(
        value["payment_intent"]
    )
    if "capture" in value:
        import capo_bedrock_agentcore.types.capture

        out["capture"] = capo_bedrock_agentcore.types.capture.serialize_json(
            value["capture"]
        )
    return out


def deserialize_json(data: dict) -> AuthorizePaymentIntentResponse:
    out: AuthorizePaymentIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntent") is not None:
        import capo_bedrock_agentcore.types.payment_intent

        out["payment_intent"] = (
            capo_bedrock_agentcore.types.payment_intent.deserialize_json(
                data["paymentIntent"]
            )
        )
    else:
        raise DeserializationError(
            "AuthorizePaymentIntentResponse.payment_intent required"
        )
    if data.get("capture") is not None:
        import capo_bedrock_agentcore.types.capture

        out["capture"] = capo_bedrock_agentcore.types.capture.deserialize_json(
            data["capture"]
        )
    return out
