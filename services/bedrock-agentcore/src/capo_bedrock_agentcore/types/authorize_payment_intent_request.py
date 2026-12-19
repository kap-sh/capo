"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AuthorizePaymentIntentRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.partner_callback_result
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id


class AuthorizePaymentIntentRequest(TypedDict, closed=True):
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
    """<p>The ID of the payment intent to authorize. The payment intent must be in the <code>INITIATED</code> status.</p>"""
    partner_callback_result: NotRequired[
        "capo_bedrock_agentcore.types.partner_callback_result.PartnerCallbackResult"
    ]
    """<p>The result that the payment provider returns after the buyer completes the provider's checkout. The content depends on the payment provider:</p> <ul> <li> <p>Amazon Pay - Required. The Amazon Pay checkout session ID.</p> </li> <li> <p>PayPal - Not required.</p> </li> <li> <p>Stripe - Not required. The buyer confirms the payment in the browser.</p> </li> </ul>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AuthorizePaymentIntentRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentIntentId"] = value["payment_intent_id"]
    if "partner_callback_result" in value:
        out["partnerCallbackResult"] = value["partner_callback_result"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> AuthorizePaymentIntentRequest:
    out: AuthorizePaymentIntentRequest = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("partnerCallbackResult") is not None:
        out["partner_callback_result"] = data["partnerCallbackResult"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out


def redact_sensitive(value: AuthorizePaymentIntentRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "partner_callback_result" in value:
        out["partner_callback_result"] = "*** Sensitive Data Redacted ***"
    return out
