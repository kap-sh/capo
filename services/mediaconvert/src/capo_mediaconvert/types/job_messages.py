"""Generated from Smithy shape ``com.amazonaws.mediaconvert#JobMessages``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of__string


class JobMessages(TypedDict, closed=True):
    info: NotRequired["capo_mediaconvert.types.__list_of__string.__listOf__string"]
    """List of messages that are informational only and don't indicate a problem with your job."""
    warning: NotRequired["capo_mediaconvert.types.__list_of__string.__listOf__string"]
    """List of messages that warn about conditions that might cause your job not to run or to fail."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobMessages:
    out: JobMessages = {}  # type: ignore[typeddict-item]
    if data.get("info") is not None:
        import capo_mediaconvert.types.__list_of__string

        out["info"] = capo_mediaconvert.types.__list_of__string._deserialize_json(
            data["info"]
        )
    if data.get("warning") is not None:
        import capo_mediaconvert.types.__list_of__string

        out["warning"] = capo_mediaconvert.types.__list_of__string._deserialize_json(
            data["warning"]
        )
    return out
