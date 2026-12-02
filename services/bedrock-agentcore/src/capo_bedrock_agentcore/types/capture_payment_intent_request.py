"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CapturePaymentIntentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_intent_amount
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id


class CapturePaymentIntentRequest(TypedDict, closed=True):
    user_id: NotRequired["capo_bedrock_agentcore.types.user_id.UserId"]
    """The user ID associated with this payment intent."""
    agent_name: NotRequired[
        "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
    ]
    """The agent name associated with this request, used for observability."""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """The ARN of the payment manager that owns this payment intent."""
    payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId"
    """The ID of the payment intent to capture (must be in AUTHORIZED or PARTIALLY_CAPTURED status)."""
    capture_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """The amount to capture. Omit to capture the remaining authorized amount."""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """Idempotency token identifying this capture. AWS SDKs and the CLI generate one automatically. An intent can be captured more than once (partial captures), so the service cannot tell a retry from a new capture on its own: the token is what makes them distinguishable. Reuse the same clientToken when retrying the same capture (the original result is returned and the provider is not charged again); a new clientToken always requests a new capture."""


# --- restJson1 ser/de ---
def serialize_json(value: CapturePaymentIntentRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentIntentId"] = value["payment_intent_id"]
    if "capture_amount" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["captureAmount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.serialize_json(
                value["capture_amount"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CapturePaymentIntentRequest:
    out: CapturePaymentIntentRequest = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("captureAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["capture_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.deserialize_json(
                data["captureAmount"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
