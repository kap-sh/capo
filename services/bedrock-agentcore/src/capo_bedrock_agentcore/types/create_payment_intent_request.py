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
    """The user ID associated with this payment intent."""
    agent_name: NotRequired[
        "capo_bedrock_agentcore.types.payment_agent_name.PaymentAgentName"
    ]
    """The agent name associated with this request, used for observability."""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """The ARN of the payment manager that owns this payment intent."""
    payment_connector_id: (
        "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId"
    )
    """The connector used for this payment intent."""
    checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails"
    """The checkout details for this payment intent including line items and total amount."""
    capture_strategy: "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy"
    """The capture timing strategy (INSTANT | FUTURE)."""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """Idempotency token to ensure request uniqueness."""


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
