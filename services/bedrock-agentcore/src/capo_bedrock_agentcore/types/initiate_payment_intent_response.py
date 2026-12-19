"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InitiatePaymentIntentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.partner_intent_data
    import capo_bedrock_agentcore.types.partner_intent_reference
    import capo_bedrock_agentcore.types.payment_connector_id
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_manager_arn


class InitiatePaymentIntentResponse(TypedDict, closed=True):
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """<p>The ARN of the payment manager.</p>"""
    payment_connector_id: (
        "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId"
    )
    """<p>The ID of the payment connector that the payment intent was initiated with.</p>"""
    payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId"
    """<p>The ID of the payment intent that was initiated.</p>"""
    partner_intent_reference: (
        "capo_bedrock_agentcore.types.partner_intent_reference.PartnerIntentReference"
    )
    """<p>The payment provider's reference for the payment session, which your checkout page uses to show the provider's payment experience.</p>"""
    partner_intent_data: (
        "capo_bedrock_agentcore.types.partner_intent_data.PartnerIntentData"
    )
    """<p>The data that your checkout page needs to show the payment provider's payment experience.</p> <p>For the <code>SETUP</code> capture strategy, this contains the URL of the Stripe-hosted Checkout Session where the buyer saves a payment method without being charged. <code>InitiatePaymentIntent</code> creates this Checkout Session; <code>CreatePaymentIntent</code> doesn't.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InitiatePaymentIntentResponse) -> dict:
    out: dict = {}
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["paymentConnectorId"] = value["payment_connector_id"]
    out["paymentIntentId"] = value["payment_intent_id"]
    out["partnerIntentReference"] = value["partner_intent_reference"]
    out["partnerIntentData"] = value["partner_intent_data"]
    return out


def deserialize_json(data: dict) -> InitiatePaymentIntentResponse:
    out: InitiatePaymentIntentResponse = {}  # type: ignore[typeddict-item]
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("paymentConnectorId") is not None:
        out["payment_connector_id"] = data["paymentConnectorId"]
    else:
        out["payment_connector_id"] = ""
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("partnerIntentReference") is not None:
        out["partner_intent_reference"] = data["partnerIntentReference"]
    else:
        out["partner_intent_reference"] = ""
    if data.get("partnerIntentData") is not None:
        out["partner_intent_data"] = data["partnerIntentData"]
    else:
        out["partner_intent_data"] = None
    return out


def redact_sensitive(value: InitiatePaymentIntentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "partner_intent_data" in value:
        out["partner_intent_data"] = "*** Sensitive Data Redacted ***"
    return out
