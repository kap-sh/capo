"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Timing``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__timestamp_unix


class Timing(TypedDict, closed=True):
    finish_time: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The time, in Unix epoch format, that the transcoding job finished"""
    start_time: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The time, in Unix epoch format, that transcoding for the job began."""
    submit_time: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The time, in Unix epoch format, that you submitted the job."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Timing:
    out: Timing = {}  # type: ignore[typeddict-item]
    if data.get("finishTime") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["finish_time"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["finishTime"]
        )
    if data.get("startTime") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["start_time"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["startTime"]
        )
    if data.get("submitTime") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["submit_time"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["submitTime"]
        )
    return out
