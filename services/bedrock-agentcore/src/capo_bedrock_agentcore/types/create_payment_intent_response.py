"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreatePaymentIntentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_intent


class CreatePaymentIntentResponse(TypedDict, closed=True):
    payment_intent: "capo_bedrock_agentcore.types.payment_intent.PaymentIntent"
    """<p>The payment intent that you created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreatePaymentIntentResponse) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.payment_intent

    out["paymentIntent"] = capo_bedrock_agentcore.types.payment_intent.serialize_json(
        value["payment_intent"]
    )
    return out


def deserialize_json(data: dict) -> CreatePaymentIntentResponse:
    out: CreatePaymentIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntent") is not None:
        import capo_bedrock_agentcore.types.payment_intent

        out["payment_intent"] = (
            capo_bedrock_agentcore.types.payment_intent.deserialize_json(
                data["paymentIntent"]
            )
        )
    else:
        raise DeserializationError(
            "CreatePaymentIntentResponse.payment_intent required"
        )
    return out
