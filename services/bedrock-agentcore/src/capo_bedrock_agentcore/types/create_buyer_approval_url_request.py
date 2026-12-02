"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreateBuyerApprovalUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.buyer_approval_parent_origin
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id


class CreateBuyerApprovalUrlRequest(TypedDict, closed=True):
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
    """The ID of the payment intent whose current version requires approval."""
    parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin"
    """The exact origin that is permitted to embed the Buyer Approval widget."""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """Idempotency token used to replay the original created URL response."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateBuyerApprovalUrlRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentIntentId"] = value["payment_intent_id"]
    out["parentOrigin"] = value["parent_origin"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateBuyerApprovalUrlRequest:
    out: CreateBuyerApprovalUrlRequest = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("parentOrigin") is not None:
        out["parent_origin"] = data["parentOrigin"]
    else:
        out["parent_origin"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
