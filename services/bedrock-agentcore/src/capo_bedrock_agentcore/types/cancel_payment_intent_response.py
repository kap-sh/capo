"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CancelPaymentIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_intent


class CancelPaymentIntentResponse(TypedDict, closed=True):
    payment_intent: "capo_bedrock_agentcore.types.payment_intent.PaymentIntent"
    """<p>The updated payment intent, with the status <code>CANCELLED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelPaymentIntentResponse) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.payment_intent

    out["paymentIntent"] = capo_bedrock_agentcore.types.payment_intent.serialize_json(
        value["payment_intent"]
    )
    return out


def deserialize_json(data: dict) -> CancelPaymentIntentResponse:
    out: CancelPaymentIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntent") is not None:
        import capo_bedrock_agentcore.types.payment_intent

        out["payment_intent"] = (
            capo_bedrock_agentcore.types.payment_intent.deserialize_json(
                data["paymentIntent"]
            )
        )
    else:
        raise DeserializationError(
            "CancelPaymentIntentResponse.payment_intent required"
        )
    return out
