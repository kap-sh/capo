"""Generated from Smithy shape ``com.amazonaws.mediaconvert#QueueTransition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__timestamp_unix


class QueueTransition(TypedDict, closed=True):
    destination_queue: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The queue that the job was on after the transition."""
    source_queue: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The queue that the job was on before the transition."""
    timestamp: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The time, in Unix epoch format, that the job moved from the source queue to the destination queue."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueueTransition:
    out: QueueTransition = {}  # type: ignore[typeddict-item]
    if data.get("destinationQueue") is not None:
        out["destination_queue"] = data["destinationQueue"]
    if data.get("sourceQueue") is not None:
        out["source_queue"] = data["sourceQueue"]
    if data.get("timestamp") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["timestamp"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["timestamp"]
        )
    return out
