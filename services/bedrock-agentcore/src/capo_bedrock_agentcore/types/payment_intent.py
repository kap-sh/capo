"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PaymentIntent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.buyer_approval_status
    import capo_bedrock_agentcore.types.capture_list
    import capo_bedrock_agentcore.types.capture_strategy
    import capo_bedrock_agentcore.types.date_timestamp
    import capo_bedrock_agentcore.types.partner_authorization_reference
    import capo_bedrock_agentcore.types.partner_intent_reference
    import capo_bedrock_agentcore.types.payment_connector_id
    import capo_bedrock_agentcore.types.payment_intent_amount
    import capo_bedrock_agentcore.types.payment_intent_checkout_details
    import capo_bedrock_agentcore.types.payment_intent_id
    import capo_bedrock_agentcore.types.payment_intent_status
    import capo_bedrock_agentcore.types.payment_intent_version
    import capo_bedrock_agentcore.types.payment_manager_arn


class PaymentIntent(TypedDict, closed=True):
    payment_intent_id: "capo_bedrock_agentcore.types.payment_intent_id.PaymentIntentId"
    """<p>The ID of the payment intent.</p>"""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """<p>The ARN of the payment manager that owns this payment intent.</p>"""
    version: "capo_bedrock_agentcore.types.payment_intent_version.PaymentIntentVersion"
    """<p>The version of the payment intent that this response represents. Buyer approval applies to a specific version.</p>"""
    buyer_approval_status: (
        "capo_bedrock_agentcore.types.buyer_approval_status.BuyerApprovalStatus"
    )
    """<p>The buyer approval status of the current version of the payment intent. Valid values:</p> <ul> <li> <p> <code>BUYER_APPROVAL_REQUIRED</code> - The buyer hasn't started approving the current version of the payment intent.</p> </li> <li> <p> <code>BUYER_APPROVAL_IN_PROGRESS</code> - The buyer opened the buyer approval URL and hasn't decided yet.</p> </li> <li> <p> <code>BUYER_APPROVAL_CONFIRMED</code> - The buyer approved the current version of the payment intent.</p> </li> <li> <p> <code>BUYER_APPROVAL_REJECTED</code> - The buyer declined the current version of the payment intent.</p> </li> <li> <p> <code>BUYER_APPROVAL_EXPIRED</code> - The buyer approval expired before the buyer decided.</p> </li> </ul>"""
    payment_connector_id: (
        "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId"
    )
    """<p>The ID of the payment connector that you specified when you created the payment intent.</p>"""
    checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails"
    """<p>The checkout details for this payment intent.</p>"""
    status: "capo_bedrock_agentcore.types.payment_intent_status.PaymentIntentStatus"
    """<p>The status of the payment intent. Valid values:</p> <ul> <li> <p> <code>CREATED</code> - The payment intent was created.</p> </li> <li> <p> <code>INITIATED</code> - The payment intent was initiated with the payment provider.</p> </li> <li> <p> <code>AUTHORIZED</code> - The funds are authorized (held) but not yet captured. Applies to the <code>FUTURE</code> capture strategy.</p> </li> <li> <p> <code>PARTIALLY_CAPTURED</code> - Part of the authorized funds was captured, and more captures can follow. For the <code>SETUP</code> capture strategy, part of the total amount was charged off-session, and more charges can follow until the total amount is reached.</p> </li> <li> <p> <code>CAPTURED</code> - The funds were captured.</p> </li> <li> <p> <code>FAILED</code> - The payment failed, for example because it was declined, the authorization expired, or a terminal error occurred.</p> </li> <li> <p> <code>CANCELLED</code> - The payment intent was cancelled before authorization, or its authorization was voided.</p> </li> <li> <p> <code>SAVE_PENDING</code> - For the <code>SETUP</code> capture strategy, the Stripe-hosted setup Checkout Session was created and is waiting for the buyer to save a payment method.</p> </li> <li> <p> <code>SAVED</code> - For the <code>SETUP</code> capture strategy, a payment method was saved and can be charged off-session.</p> </li> <li> <p> <code>SAVE_FAILED</code> - For the <code>SETUP</code> capture strategy, the buyer abandoned or failed to save a payment method. This status is terminal.</p> </li> <li> <p> <code>REAUTH_REQUIRED</code> - For the <code>SETUP</code> capture strategy, the first off-session charge requires the buyer to authenticate again. This status is terminal. A later charge that requires authentication fails without changing a <code>PARTIALLY_CAPTURED</code> payment intent.</p> </li> <li> <p> <code>PAYMENT_DECLINED</code> - For the <code>SETUP</code> capture strategy, the first off-session charge against the saved payment method was declined. This status is terminal. A later declined charge fails without changing a <code>PARTIALLY_CAPTURED</code> payment intent.</p> </li> </ul>"""
    capture_strategy: NotRequired[
        "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy"
    ]
    """<p>When the funds are captured. You set it when you create the payment intent. Valid values:</p> <ul> <li> <p> <code>INSTANT</code> - Captures the funds when the payment intent is authorized.</p> </li> <li> <p> <code>FUTURE</code> - Holds the funds when the payment intent is authorized, so that you can capture them later with <code>CapturePaymentIntent</code>.</p> </li> <li> <p> <code>SETUP</code> - Saves a payment method without charging it. The service starts a Stripe-hosted Checkout Session in setup mode. Later <code>CapturePaymentIntent</code> calls charge the saved payment method off-session, one or more times, until the charges reach the total amount. Use it with the <code>UPTO</code> amount mode. Supported for Stripe payment connectors only.</p> </li> </ul>"""
    authorized_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The amount held at authorization, for the <code>FUTURE</code> capture strategy. It is normally equal to <code>checkoutDetails.totalAmount</code>.</p>"""
    captured_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """<p>The total amount captured across all captures.</p>"""
    partner_intent_reference: NotRequired[
        "capo_bedrock_agentcore.types.partner_intent_reference.PartnerIntentReference"
    ]
    """<p>The payment provider's reference for the payment session that <code>InitiatePaymentIntent</code> created.</p>"""
    partner_authorization_reference: NotRequired[
        "capo_bedrock_agentcore.types.partner_authorization_reference.PartnerAuthorizationReference"
    ]
    """<p>The payment provider's authorization reference, such as the Stripe PaymentIntent ID, the PayPal authorization ID, or the Amazon Pay charge ID. It is used to capture or cancel the payment intent.</p>"""
    captures: NotRequired["capo_bedrock_agentcore.types.capture_list.CaptureList"]
    """<p>The captures of this payment intent, returned by <code>GetPaymentIntent</code>. The list is empty until the first capture.</p>"""
    created_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """<p>The time when the payment intent was created.</p>"""
    updated_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """<p>The time when the payment intent was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PaymentIntent) -> dict:
    out: dict = {}
    out["paymentIntentId"] = value["payment_intent_id"]
    out["paymentManagerArn"] = value["payment_manager_arn"]
    out["version"] = value["version"]
    import capo_bedrock_agentcore.types.buyer_approval_status

    out["buyerApprovalStatus"] = (
        capo_bedrock_agentcore.types.buyer_approval_status.serialize_json(
            value["buyer_approval_status"]
        )
    )
    out["paymentConnectorId"] = value["payment_connector_id"]
    import capo_bedrock_agentcore.types.payment_intent_checkout_details

    out["checkoutDetails"] = (
        capo_bedrock_agentcore.types.payment_intent_checkout_details.serialize_json(
            value["checkout_details"]
        )
    )
    import capo_bedrock_agentcore.types.payment_intent_status

    out["status"] = capo_bedrock_agentcore.types.payment_intent_status.serialize_json(
        value["status"]
    )
    if "capture_strategy" in value:
        import capo_bedrock_agentcore.types.capture_strategy

        out["captureStrategy"] = (
            capo_bedrock_agentcore.types.capture_strategy.serialize_json(
                value["capture_strategy"]
            )
        )
    if "authorized_amount" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["authorizedAmount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.serialize_json(
                value["authorized_amount"]
            )
        )
    if "captured_amount" in value:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["capturedAmount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.serialize_json(
                value["captured_amount"]
            )
        )
    if "partner_intent_reference" in value:
        out["partnerIntentReference"] = value["partner_intent_reference"]
    if "partner_authorization_reference" in value:
        out["partnerAuthorizationReference"] = value["partner_authorization_reference"]
    if "captures" in value:
        import capo_bedrock_agentcore.types.capture_list

        out["captures"] = capo_bedrock_agentcore.types.capture_list.serialize_json(
            value["captures"]
        )
    import capo_bedrock_agentcore.types.date_timestamp

    out["createdAt"] = capo_bedrock_agentcore.types.date_timestamp.serialize_json(
        value["created_at"]
    )
    import capo_bedrock_agentcore.types.date_timestamp

    out["updatedAt"] = capo_bedrock_agentcore.types.date_timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> PaymentIntent:
    out: PaymentIntent = {}  # type: ignore[typeddict-item]
    if data.get("paymentIntentId") is not None:
        out["payment_intent_id"] = data["paymentIntentId"]
    else:
        out["payment_intent_id"] = ""
    if data.get("paymentManagerArn") is not None:
        out["payment_manager_arn"] = data["paymentManagerArn"]
    else:
        out["payment_manager_arn"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("buyerApprovalStatus") is not None:
        import capo_bedrock_agentcore.types.buyer_approval_status

        out["buyer_approval_status"] = (
            capo_bedrock_agentcore.types.buyer_approval_status.deserialize_json(
                data["buyerApprovalStatus"]
            )
        )
    else:
        import typing

        out["buyer_approval_status"] = typing.cast(
            "capo_bedrock_agentcore.types.buyer_approval_status.BuyerApprovalStatus", ""
        )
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
        raise DeserializationError("PaymentIntent.checkout_details required")
    if data.get("status") is not None:
        import capo_bedrock_agentcore.types.payment_intent_status

        out["status"] = (
            capo_bedrock_agentcore.types.payment_intent_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore.types.payment_intent_status.PaymentIntentStatus", ""
        )
    if data.get("captureStrategy") is not None:
        import capo_bedrock_agentcore.types.capture_strategy

        out["capture_strategy"] = (
            capo_bedrock_agentcore.types.capture_strategy.deserialize_json(
                data["captureStrategy"]
            )
        )
    if data.get("authorizedAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["authorized_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.deserialize_json(
                data["authorizedAmount"]
            )
        )
    if data.get("capturedAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["captured_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.deserialize_json(
                data["capturedAmount"]
            )
        )
    if data.get("partnerIntentReference") is not None:
        out["partner_intent_reference"] = data["partnerIntentReference"]
    if data.get("partnerAuthorizationReference") is not None:
        out["partner_authorization_reference"] = data["partnerAuthorizationReference"]
    if data.get("captures") is not None:
        import capo_bedrock_agentcore.types.capture_list

        out["captures"] = capo_bedrock_agentcore.types.capture_list.deserialize_json(
            data["captures"]
        )
    if data.get("createdAt") is not None:
        import capo_bedrock_agentcore.types.date_timestamp

        out["created_at"] = (
            capo_bedrock_agentcore.types.date_timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore.types.date_timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore.types.date_timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
