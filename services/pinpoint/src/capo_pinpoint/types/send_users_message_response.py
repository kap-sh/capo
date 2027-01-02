"""Generated from Smithy shape ``com.amazonaws.pinpoint#SendUsersMessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.map_of_map_of_endpoint_message_result


class SendUsersMessageResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application that was used to send the message.</p>"""
    request_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier that was assigned to the message request.</p>"""
    result: NotRequired[
        "capo_pinpoint.types.map_of_map_of_endpoint_message_result.MapOfMapOfEndpointMessageResult"
    ]
    """<p>An object that indicates which endpoints the message was sent to, for each user. The object lists user IDs and, for each user ID, provides the endpoint IDs that the message was sent to. For each endpoint ID, it provides an EndpointMessageResult object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendUsersMessageResponse:
    out: SendUsersMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Result") is not None:
        import capo_pinpoint.types.map_of_map_of_endpoint_message_result

        out["result"] = (
            capo_pinpoint.types.map_of_map_of_endpoint_message_result._deserialize_json(
                data["Result"]
            )
        )
    return out
