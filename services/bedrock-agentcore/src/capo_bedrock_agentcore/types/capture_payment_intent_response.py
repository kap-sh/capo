"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CapturePaymentIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture
    import capo_bedrock_agentcore.types.payment_intent


class CapturePaymentIntentResponse(TypedDict, closed=True):
    payment_intent: "capo_bedrock_agentcore.types.payment_intent.PaymentIntent"
    """<p>The updated payment intent, with the status <code>CAPTURED</code> or <code>PARTIALLY_CAPTURED</code> and the updated <code>capturedAmount</code>.</p>"""
    capture: "capo_bedrock_agentcore.types.capture.Capture"
    """<p>The capture that was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CapturePaymentIntentResponse) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.payment_intent

    out["paymentIntent"] = capo_bedrock_agentcore.types.payment_intent.serialize_json(
        value["payment_intent"]
    )
    import capo_bedrock_agentcore.types.capture

    out["capture"] = capo_bedrock_agentcore.types.capture.serialize_json(
        value["capture"]
    )
    return out


def deserialize_json(data: dict) -> CapturePaymentIntentResponse:
    out: CapturePaymentIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntent") is not None:
        import capo_bedrock_agentcore.types.payment_intent

        out["payment_intent"] = (
            capo_bedrock_agentcore.types.payment_intent.deserialize_json(
                data["paymentIntent"]
            )
        )
    else:
        raise DeserializationError(
            "CapturePaymentIntentResponse.payment_intent required"
        )
    if data.get("capture") is not None:
        import capo_bedrock_agentcore.types.capture

        out["capture"] = capo_bedrock_agentcore.types.capture.deserialize_json(
            data["capture"]
        )
    else:
        raise DeserializationError("CapturePaymentIntentResponse.capture required")
    return out
