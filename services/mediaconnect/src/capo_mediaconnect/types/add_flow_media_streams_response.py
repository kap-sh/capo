"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowMediaStreamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_media_stream


class AddFlowMediaStreamsResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that you added media streams to.</p>"""
    media_streams: NotRequired[
        "capo_mediaconnect.types.__list_of_media_stream.__listOfMediaStream"
    ]
    """<p> The media streams that you added to the flow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddFlowMediaStreamsResponse:
    out: AddFlowMediaStreamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("mediaStreams") is not None:
        import capo_mediaconnect.types.__list_of_media_stream

        out["media_streams"] = (
            capo_mediaconnect.types.__list_of_media_stream._deserialize_json(
                data["mediaStreams"]
            )
        )
    return out
