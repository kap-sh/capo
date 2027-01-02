"""Generated from Smithy shape ``com.amazonaws.mediaconvert#TrackMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of__integer


class TrackMapping(TypedDict, closed=True):
    audio_track_indexes: NotRequired[
        "capo_mediaconvert.types.__list_of__integer.__listOf__integer"
    ]
    """The index numbers of the audio tracks in your media file."""
    data_track_indexes: NotRequired[
        "capo_mediaconvert.types.__list_of__integer.__listOf__integer"
    ]
    """The index numbers of the data tracks in your media file."""
    video_track_indexes: NotRequired[
        "capo_mediaconvert.types.__list_of__integer.__listOf__integer"
    ]
    """The index numbers of the video tracks in your media file."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TrackMapping:
    out: TrackMapping = {}  # type: ignore[typeddict-item]
    if data.get("audioTrackIndexes") is not None:
        import capo_mediaconvert.types.__list_of__integer

        out["audio_track_indexes"] = (
            capo_mediaconvert.types.__list_of__integer._deserialize_json(
                data["audioTrackIndexes"]
            )
        )
    if data.get("dataTrackIndexes") is not None:
        import capo_mediaconvert.types.__list_of__integer

        out["data_track_indexes"] = (
            capo_mediaconvert.types.__list_of__integer._deserialize_json(
                data["dataTrackIndexes"]
            )
        )
    if data.get("videoTrackIndexes") is not None:
        import capo_mediaconvert.types.__list_of__integer

        out["video_track_indexes"] = (
            capo_mediaconvert.types.__list_of__integer._deserialize_json(
                data["videoTrackIndexes"]
            )
        )
    return out
