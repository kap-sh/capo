"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreatePaymentSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_session


class CreatePaymentSessionResponse(TypedDict, closed=True):
    payment_session: "capo_bedrock_agentcore.types.payment_session.PaymentSession"
    """<p>The created payment session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePaymentSessionResponse:
    out: CreatePaymentSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentSession") is not None:
        import capo_bedrock_agentcore.types.payment_session

        out["payment_session"] = (
            capo_bedrock_agentcore.types.payment_session._deserialize_json(
                data["paymentSession"]
            )
        )
    else:
        raise DeserializationError(
            "CreatePaymentSessionResponse.payment_session required"
        )
    return out
