"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetPaymentIntentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id


class GetPaymentIntentRequest(TypedDict, closed=True):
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
    """<p>The ID of the payment intent to get.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPaymentIntentRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentIntentId"] = value["payment_intent_id"]
    return out


def deserialize_json(data: dict) -> GetPaymentIntentRequest:
    out: GetPaymentIntentRequest = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    return out
