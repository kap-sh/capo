"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateFlowMediaStreamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream


class UpdateFlowMediaStreamResponse(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p>The ARN of the flow that is associated with the media stream that you updated. </p>"""
    media_stream: NotRequired["capo_mediaconnect.types.media_stream.MediaStream"]
    """<p>The media stream that you updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateFlowMediaStreamResponse:
    out: UpdateFlowMediaStreamResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("mediaStream") is not None:
        import capo_mediaconnect.types.media_stream

        out["media_stream"] = capo_mediaconnect.types.media_stream._deserialize_json(
            data["mediaStream"]
        )
    return out
