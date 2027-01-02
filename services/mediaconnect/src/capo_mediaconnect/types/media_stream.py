"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MediaStream``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.media_stream_attributes
    import capo_mediaconnect.types.media_stream_type


class MediaStream(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_mediaconnect.types.media_stream_attributes.MediaStreamAttributes"
    ]
    """<p> Attributes that are related to the media stream.</p>"""
    clock_rate: NotRequired["int"]
    """<p> The sample rate for the stream. This value is measured in Hz.</p>"""
    description: NotRequired["str"]
    """<p> A description that can help you quickly identify what your media stream is used for.</p>"""
    fmt: NotRequired["int"]
    """<p> The format type number (sometimes referred to as RTP payload type) of the media stream. MediaConnect assigns this value to the media stream. For ST 2110 JPEG XS outputs, you need to provide this value to the receiver.</p>"""
    media_stream_id: NotRequired["int"]
    """<p> A unique identifier for the media stream. </p>"""
    media_stream_name: NotRequired["str"]
    """<p> A name that helps you distinguish one media stream from another. </p>"""
    media_stream_type: NotRequired[
        "capo_mediaconnect.types.media_stream_type.MediaStreamType"
    ]
    """<p> The type of media stream. </p>"""
    video_format: NotRequired["str"]
    """<p> The resolution of the video. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MediaStream:
    out: MediaStream = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_mediaconnect.types.media_stream_attributes

        out["attributes"] = (
            capo_mediaconnect.types.media_stream_attributes._deserialize_json(
                data["attributes"]
            )
        )
    if data.get("clockRate") is not None:
        out["clock_rate"] = data["clockRate"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("fmt") is not None:
        out["fmt"] = data["fmt"]
    if data.get("mediaStreamId") is not None:
        out["media_stream_id"] = data["mediaStreamId"]
    if data.get("mediaStreamName") is not None:
        out["media_stream_name"] = data["mediaStreamName"]
    if data.get("mediaStreamType") is not None:
        import capo_mediaconnect.types.media_stream_type

        out["media_stream_type"] = (
            capo_mediaconnect.types.media_stream_type._deserialize_json(
                data["mediaStreamType"]
            )
        )
    if data.get("videoFormat") is not None:
        out["video_format"] = data["videoFormat"]
    return out
