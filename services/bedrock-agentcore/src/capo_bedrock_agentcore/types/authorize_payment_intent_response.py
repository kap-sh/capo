"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AuthorizePaymentIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture
    import capo_bedrock_agentcore.types.payment_intent


class AuthorizePaymentIntentResponse(TypedDict, closed=True):
    payment_intent: "capo_bedrock_agentcore.types.payment_intent.PaymentIntent"
    """The updated payment intent (status AUTHORIZED for FUTURE, CAPTURED for INSTANT). For INSTANT, if the provider accepted the capture but has not settled it (capture status CAPTURE_PENDING), the intent stays INITIATED; call AuthorizePaymentIntent again to refresh it. Its partnerAuthorizationReference carries the provider authorization reference."""
    capture: NotRequired["capo_bedrock_agentcore.types.capture.Capture"]
    """The capture created when captureStrategy=INSTANT (funds captured at authorization)."""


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
