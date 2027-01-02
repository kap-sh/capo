"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ProcessPaymentRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_input
    import capo_bedrock_agentcore.types.payment_instrument_id
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.payment_session_id
    import capo_bedrock_agentcore.types.payment_type
    import capo_bedrock_agentcore.types.user_id


class ProcessPaymentRequest(TypedDict, closed=True):
    user_id: NotRequired["capo_bedrock_agentcore.types.user_id.UserId"]
    """<p>The user ID associated with this payment.</p>"""
    agent_name: NotRequired[
        "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
    ]
    """<p>The agent name associated with this request, used for observability.</p>"""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """<p>The ARN of the payment manager.</p>"""
    payment_session_id: (
        "capo_bedrock_agentcore.types.payment_session_id.PaymentSessionId"
    )
    """<p>The ID of the payment session.</p>"""
    payment_instrument_id: (
        "capo_bedrock_agentcore.types.payment_instrument_id.PaymentInstrumentId"
    )
    """<p>The ID of the payment instrument to use. For the <code>CRYPTO_X402</code> and <code>MPP</code> payment types, specify the ID of a payment instrument that you created. For the <code>AWS_BILLING_X402</code> payment type, specify the service-managed instrument ID <code>aws.agentcorepayments.awsbilling.v1</code>. You don't create this instrument; it's available for any payment manager that has an Amazon Web Services Billing payment connector.</p>"""
    payment_type: "capo_bedrock_agentcore.types.payment_type.PaymentType"
    """<p>The type of payment to process.</p>"""
    payment_input: "capo_bedrock_agentcore.types.payment_input.PaymentInput"
    """<p>The payment input details specific to the payment type.</p>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProcessPaymentRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentSessionId"] = value["payment_session_id"]
    out["paymentInstrumentId"] = value["payment_instrument_id"]
    import capo_bedrock_agentcore.types.payment_type

    out["paymentType"] = capo_bedrock_agentcore.types.payment_type._serialize_json(
        value["payment_type"]
    )
    import capo_bedrock_agentcore.types.payment_input

    out["paymentInput"] = capo_bedrock_agentcore.types.payment_input._serialize_json(
        value["payment_input"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def _redact_sensitive(value: ProcessPaymentRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payment_input" in value:
        import capo_bedrock_agentcore.types.payment_input

        out["payment_input"] = (
            capo_bedrock_agentcore.types.payment_input._redact_sensitive(
                value["payment_input"]
            )
        )
    return out
