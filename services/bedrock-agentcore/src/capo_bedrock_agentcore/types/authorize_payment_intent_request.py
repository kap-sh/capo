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
    """The ID of the payment intent to authorize (must be in INITIATED status)."""
    partner_callback_result: NotRequired[
        "capo_bedrock_agentcore.types.partner_callback_result.PartnerCallbackResult"
    ]
    """Optional callback result returned by the payment partner after browser interaction. Stripe and PayPal do not require it in the current flow; Amazon Pay uses it."""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """Idempotency token to ensure request uniqueness."""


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
