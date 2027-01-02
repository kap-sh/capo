"""Generated from Smithy shape ``com.amazonaws.pinpoint#EndpointMessageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.delivery_status


class EndpointMessageResult(TypedDict, closed=True):
    address: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The endpoint address that the message was delivered to.</p>"""
    delivery_status: NotRequired["capo_pinpoint.types.delivery_status.DeliveryStatus"]
    """<p>The delivery status of the message. Possible values are:</p> <ul> <li><p>DUPLICATE - The endpoint address is a duplicate of another endpoint address. Amazon Pinpoint won't attempt to send the message again.</p></li> <li><p>OPT_OUT - The user who's associated with the endpoint has opted out of receiving messages from you. Amazon Pinpoint won't attempt to send the message again.</p></li> <li><p>PERMANENT_FAILURE - An error occurred when delivering the message to the endpoint. Amazon Pinpoint won't attempt to send the message again.</p></li> <li><p>SUCCESSFUL - The message was successfully delivered to the endpoint.</p></li> <li><p>TEMPORARY_FAILURE - A temporary error occurred. Amazon Pinpoint won't attempt to send the message again.</p></li> <li><p>THROTTLED - Amazon Pinpoint throttled the operation to send the message to the endpoint.</p></li> <li><p>UNKNOWN_FAILURE - An unknown error occurred.</p></li></ul>"""
    message_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the message that was sent.</p>"""
    status_code: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The downstream service status code for delivering the message.</p>"""
    status_message: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The status message for delivering the message.</p>"""
    updated_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>For push notifications that are sent through the GCM channel, specifies whether the endpoint's device registration token was updated as part of delivering the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointMessageResult:
    out: EndpointMessageResult = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("DeliveryStatus") is not None:
        import capo_pinpoint.types.delivery_status

        out["delivery_status"] = capo_pinpoint.types.delivery_status._deserialize_json(
            data["DeliveryStatus"]
        )
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("StatusCode") is not None:
        out["status_code"] = data["StatusCode"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("UpdatedToken") is not None:
        out["updated_token"] = data["UpdatedToken"]
    return out
