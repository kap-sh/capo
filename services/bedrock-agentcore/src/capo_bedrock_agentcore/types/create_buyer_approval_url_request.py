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
    """<p>The ID of the payment intent whose current version the buyer approves.</p>"""
    parent_origin: "capo_bedrock_agentcore.types.buyer_approval_parent_origin.BuyerApprovalParentOrigin"
    """<p>The exact origin of the web page that is permitted to embed the buyer approval widget.</p>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. A retry with the same token returns the original URL.</p>"""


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
