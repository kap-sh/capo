"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowMediaStreamsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_add_media_stream_request
    import capo_mediaconnect.types.flow_arn


class AddFlowMediaStreamsRequest(TypedDict, closed=True):
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The Amazon Resource Name (ARN) of the flow.</p>"""
    media_streams: NotRequired[
        "capo_mediaconnect.types.__list_of_add_media_stream_request.__listOfAddMediaStreamRequest"
    ]
    """<p> The media streams that you want to add to the flow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AddFlowMediaStreamsRequest) -> dict:
    out: dict = {}
    if "media_streams" in value:
        import capo_mediaconnect.types.__list_of_add_media_stream_request

        out["mediaStreams"] = (
            capo_mediaconnect.types.__list_of_add_media_stream_request.serialize_json(
                value["media_streams"]
            )
        )
    return out


def deserialize_json(data: dict) -> AddFlowMediaStreamsRequest:
    out: AddFlowMediaStreamsRequest = {}  # type: ignore[typeddict-item]
    if data.get("FlowArn") is not None:
        out["flow_arn"] = data["FlowArn"]
    else:
        out["flow_arn"] = ""
    if data.get("mediaStreams") is not None:
        import capo_mediaconnect.types.__list_of_add_media_stream_request

        out["media_streams"] = (
            capo_mediaconnect.types.__list_of_add_media_stream_request.deserialize_json(
                data["mediaStreams"]
            )
        )
    return out
