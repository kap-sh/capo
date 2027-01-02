"""Generated from Smithy shape ``com.amazonaws.pinpoint#MessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.map_of_endpoint_message_result
    import capo_pinpoint.types.map_of_message_result


class MessageResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application that was used to send the message.</p>"""
    endpoint_result: NotRequired[
        "capo_pinpoint.types.map_of_endpoint_message_result.MapOfEndpointMessageResult"
    ]
    """<p>A map that contains a multipart response for each address that the message was sent to. In the map, the endpoint ID is the key and the result is the value.</p>"""
    request_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The identifier for the original request that the message was delivered for.</p>"""
    result: NotRequired["capo_pinpoint.types.map_of_message_result.MapOfMessageResult"]
    """<p>A map that contains a multipart response for each address (email address, phone number, or push notification token) that the message was sent to. In the map, the address is the key and the result is the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageResponse:
    out: MessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("EndpointResult") is not None:
        import capo_pinpoint.types.map_of_endpoint_message_result

        out["endpoint_result"] = (
            capo_pinpoint.types.map_of_endpoint_message_result._deserialize_json(
                data["EndpointResult"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Result") is not None:
        import capo_pinpoint.types.map_of_message_result

        out["result"] = capo_pinpoint.types.map_of_message_result._deserialize_json(
            data["Result"]
        )
    return out
