"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#Capture``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.capture_id
    import capo_bedrock_agentcore.types.capture_status
    import capo_bedrock_agentcore.types.date_timestamp
    import capo_bedrock_agentcore.types.partner_capture_reference
    import capo_bedrock_agentcore.types.payment_intent_amount


class Capture(TypedDict, closed=True):
    capture_id: "capo_bedrock_agentcore.types.capture_id.CaptureId"
    """<p>The ID of the capture.</p>"""
    capture_amount: (
        "capo_bedrock_agentcore.types.payment_intent_amount.PaymentIntentAmount"
    )
    """<p>The amount captured.</p>"""
    status: "capo_bedrock_agentcore.types.capture_status.CaptureStatus"
    """<p>The status of the capture. Valid values:</p> <ul> <li> <p> <code>CAPTURE_PENDING</code> - The payment provider accepted the capture but hasn't confirmed it yet, for example a PayPal capture with the status <code>PENDING</code> or an Amazon Pay capture with the status <code>Pending</code>. A pending capture isn't counted in the payment intent's <code>capturedAmount</code> until it settles.</p> </li> <li> <p> <code>CAPTURED</code> - The funds were captured.</p> </li> <li> <p> <code>FAILED</code> - The capture failed.</p> </li> </ul>"""
    partner_capture_reference: NotRequired[
        "capo_bedrock_agentcore.types.partner_capture_reference.PartnerCaptureReference"
    ]
    """<p>The payment provider's reference for the capture, such as the Stripe PaymentIntent or charge ID, or the PayPal or Amazon Pay capture ID.</p>"""
    created_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """<p>The time when the capture was created.</p>"""
    updated_at: "capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"
    """<p>The time when the capture was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Capture) -> dict:
    out: dict = {}
    out["captureId"] = value["capture_id"]
    import capo_bedrock_agentcore.types.payment_intent_amount

    out["captureAmount"] = (
        capo_bedrock_agentcore.types.payment_intent_amount.serialize_json(
            value["capture_amount"]
        )
    )
    import capo_bedrock_agentcore.types.capture_status

    out["status"] = capo_bedrock_agentcore.types.capture_status.serialize_json(
        value["status"]
    )
    if "partner_capture_reference" in value:
        out["partnerCaptureReference"] = value["partner_capture_reference"]
    import capo_bedrock_agentcore.types.date_timestamp

    out["createdAt"] = capo_bedrock_agentcore.types.date_timestamp.serialize_json(
        value["created_at"]
    )
    import capo_bedrock_agentcore.types.date_timestamp

    out["updatedAt"] = capo_bedrock_agentcore.types.date_timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> Capture:
    out: Capture = {}  # type: ignore[typeddict-item]
    if data.get("captureId") is not None:
        out["capture_id"] = data["captureId"]
    else:
        out["capture_id"] = ""
    if data.get("captureAmount") is not None:
        import capo_bedrock_agentcore.types.payment_intent_amount

        out["capture_amount"] = (
            capo_bedrock_agentcore.types.payment_intent_amount.deserialize_json(
                data["captureAmount"]
            )
        )
    else:
        raise DeserializationError("Capture.capture_amount required")
    if data.get("status") is not None:
        import capo_bedrock_agentcore.types.capture_status

        out["status"] = capo_bedrock_agentcore.types.capture_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore.types.capture_status.CaptureStatus", ""
        )
    if data.get("partnerCaptureReference") is not None:
        out["partner_capture_reference"] = data["partnerCaptureReference"]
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
