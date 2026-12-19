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
    """<p>The user ID associated with this payment intent.</p>"""
    agent_name: NotRequired[
        "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
    ]
    """<p>The agent name associated with this request, used for observability.</p>"""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """<p>The ARN of the payment manager that owns this payment intent.</p>"""
    payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId"
    """<p>The ID of the payment intent to capture. The payment intent must be in the <code>AUTHORIZED</code> or <code>PARTIALLY_CAPTURED</code> status, or, for the <code>SETUP</code> capture strategy, in the <code>SAVED</code> status.</p>"""
    capture_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The amount to capture. If you omit it, the service captures the remaining authorized amount, or, for the <code>SETUP</code> capture strategy, charges the rest of the total amount.</p>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier for this capture. The Amazon Web Services SDKs and the Amazon Web Services CLI generate one automatically.</p> <p>Because you can capture a payment intent more than once, the token is what distinguishes a retry from a new capture. To retry a capture, use the same <code>clientToken</code>: the original result is returned, and the payment provider doesn't charge the buyer again. A new <code>clientToken</code> always requests a new capture.</p>"""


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
