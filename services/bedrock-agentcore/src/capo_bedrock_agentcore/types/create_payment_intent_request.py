"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreatePaymentIntentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture_strategy
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.payment_agent_name
    import capo_bedrock_agentcore.types.payment_connector_id
    import capo_bedrock_agentcore.types.payment_intent_checkout_details
    import capo_bedrock_agentcore.types.payment_manager_arn
    import capo_bedrock_agentcore.types.user_id


class CreatePaymentIntentRequest(TypedDict, closed=True):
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
    payment_connector_id: (
        "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId"
    )
    """<p>The ID of the payment connector that processes this payment intent.</p>"""
    checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails"
    """<p>The checkout details for this payment intent, including the line items and the total amount.</p>"""
    capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy"
    """<p>When the funds are captured. Valid values:</p> <ul> <li> <p> <code>INSTANT</code> - Captures the funds when the payment intent is authorized.</p> </li> <li> <p> <code>FUTURE</code> - Holds the funds when the payment intent is authorized, so that you can capture them later with <code>CapturePaymentIntent</code>.</p> </li> <li> <p> <code>SETUP</code> - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later <code>CapturePaymentIntent</code> calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the <code>UPTO</code> amount mode. Supported for Stripe payment connectors only.</p> </li> </ul>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreatePaymentIntentRequest) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentConnectorId"] = value["payment_connector_id"]
    import capo_bedrock_agentcore.types.payment_intent_checkout_details

    out["checkoutDetails"] = (
        capo_bedrock_agentcore.types.payment_intent_checkout_details.serialize_json(
            value["checkout_details"]
        )
    )
    import capo_bedrock_agentcore.types.capture_strategy

    out["captureStrategy"] = (
        capo_bedrock_agentcore.types.capture_strategy.serialize_json(
            value["capture_strategy"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreatePaymentIntentRequest:
    out: CreatePaymentIntentRequest = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentConnectorId") is not None:
        out["payment_connector_id"] = data["paymentConnectorId"]
    else:
        out["payment_connector_id"] = ""
    if data.get("checkoutDetails") is not None:
        import capo_bedrock_agentcore.types.payment_intent_checkout_details

        out["checkout_details"] = (
            capo_bedrock_agentcore.types.payment_intent_checkout_details.deserialize_json(
                data["checkoutDetails"]
            )
        )
    else:
        raise DeserializationError(
            "CreatePaymentIntentRequest.checkout_details required"
        )
    if data.get("captureStrategy") is not None:
        import capo_bedrock_agentcore.types.capture_strategy

        out["capture_strategy"] = (
            capo_bedrock_agentcore.types.capture_strategy.deserialize_json(
                data["captureStrategy"]
            )
        )
    else:
        import typing

        out["capture_strategy"] = typing.cast(
            "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy", ""
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
