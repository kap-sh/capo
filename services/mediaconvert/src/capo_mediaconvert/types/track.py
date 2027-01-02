"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Track``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__double
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.audio_properties
    import capo_mediaconvert.types.codec
    import capo_mediaconvert.types.data_properties
    import capo_mediaconvert.types.track_type
    import capo_mediaconvert.types.video_properties


class Track(TypedDict, closed=True):
    audio_properties: NotRequired[
        "capo_mediaconvert.types.audio_properties.AudioProperties"
    ]
    """Details about the media file's audio track."""
    codec: NotRequired["capo_mediaconvert.types.codec.Codec"]
    """The codec of the audio or video track, or caption format of the data track."""
    data_properties: NotRequired[
        "capo_mediaconvert.types.data_properties.DataProperties"
    ]
    """Details about the media file's data track."""
    duration: NotRequired["capo_mediaconvert.types.__double.__double"]
    """The duration of the track, in seconds."""
    index: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The unique index number of the track, starting at 1."""
    track_type: NotRequired["capo_mediaconvert.types.track_type.TrackType"]
    """The type of track: video, audio, or data."""
    video_properties: NotRequired[
        "capo_mediaconvert.types.video_properties.VideoProperties"
    ]
    """Details about the media file's video track."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Track:
    out: Track = {}  # type: ignore[typeddict-item]
    if data.get("audioProperties") is not None:
        import capo_mediaconvert.types.audio_properties

        out["audio_properties"] = (
            capo_mediaconvert.types.audio_properties._deserialize_json(
                data["audioProperties"]
            )
        )
    if data.get("codec") is not None:
        import capo_mediaconvert.types.codec

        out["codec"] = capo_mediaconvert.types.codec._deserialize_json(data["codec"])
    if data.get("dataProperties") is not None:
        import capo_mediaconvert.types.data_properties

        out["data_properties"] = (
            capo_mediaconvert.types.data_properties._deserialize_json(
                data["dataProperties"]
            )
        )
    if data.get("duration") is not None:
        out["duration"] = float(data["duration"])
    if data.get("index") is not None:
        out["index"] = data["index"]
    if data.get("trackType") is not None:
        import capo_mediaconvert.types.track_type

        out["track_type"] = capo_mediaconvert.types.track_type._deserialize_json(
            data["trackType"]
        )
    if data.get("videoProperties") is not None:
        import capo_mediaconvert.types.video_properties

        out["video_properties"] = (
            capo_mediaconvert.types.video_properties._deserialize_json(
                data["videoProperties"]
            )
        )
    return out
