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
    """The unique identifier for this payment intent."""
    payment_manager_arn: (
        "capo_bedrock_agentcore.types.payment_manager_arn.PaymentManagerArn"
    )
    """The ARN of the payment manager that owns this payment intent."""
    version: "capo_bedrock_agentcore.types.payment_intent_version.PaymentIntentVersion"
    """The immutable version represented by this response."""
    buyer_approval_status: (
        "capo_bedrock_agentcore.types.buyer_approval_status.BuyerApprovalStatus"
    )
    """Buyer Approval state for the current PaymentIntent version."""
    payment_connector_id: (
        "capo_bedrock_agentcore.types.payment_connector_id.PaymentConnectorId"
    )
    """The single connector selected when this payment intent was created."""
    checkout_details: "capo_bedrock_agentcore.types.payment_intent_checkout_details.PaymentIntentCheckoutDetails"
    """The checkout details for this payment intent."""
    status: "capo_bedrock_agentcore.types.payment_intent_status.PaymentIntentStatus"
    """The current status of this payment intent."""
    capture_strategy: NotRequired[
        "capo_bedrock_agentcore.types.capture_strategy.CaptureStrategy"
    ]
    """The capture timing strategy for this intent (INSTANT | FUTURE). Set at CreatePaymentIntent."""
    authorized_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """The amount held at Authorize (for FUTURE); normally equal to checkoutDetails.totalAmount."""
    captured_amount: NotRequired[
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    ]
    """The cumulative amount captured across all captures (aggregate roll-up)."""
    partner_intent_reference: NotRequired[
        "capo_bedrock_agentcore.types.partner_intent_reference.PartnerIntentReference"
    ]
    """The PSP session reference created by InitiatePaymentIntent."""
    partner_authorization_reference: NotRequired[
        "capo_bedrock_agentcore.types.partner_authorization_reference.PartnerAuthorizationReference"
    ]
    """The provider authorization reference produced at Authorize (Stripe pi_, PayPal authorization_id, Amazon Pay chargeId). Consumed by CapturePaymentIntent and CancelPaymentIntent."""
    captures: NotRequired["capo_bedrock_agentcore.types.capture_list.CaptureList"]
    """The captures created against this intent (populated on Get). Empty until first capture."""
    created_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """The timestamp when this payment intent was created."""
    updated_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """The timestamp when this payment intent was last updated."""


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
