"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Metadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__long
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__timestamp_unix


class Metadata(TypedDict, closed=True):
    e_tag: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The entity tag (ETag) of the file."""
    file_size: NotRequired["capo_mediaconvert.types.__long.__long"]
    """The size of the media file, in bytes."""
    last_modified: NotRequired[
        "capo_mediaconvert.types.__timestamp_unix.__timestampUnix"
    ]
    """The last modification timestamp of the media file, in Unix time."""
    mime_type: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The MIME type of the media file."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metadata:
    out: Metadata = {}  # type: ignore[typeddict-item]
    if data.get("eTag") is not None:
        out["e_tag"] = data["eTag"]
    if data.get("fileSize") is not None:
        out["file_size"] = data["fileSize"]
    if data.get("lastModified") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["last_modified"] = (
            capo_mediaconvert.types.__timestamp_unix._deserialize_json(
                data["lastModified"]
            )
        )
    if data.get("mimeType") is not None:
        out["mime_type"] = data["mimeType"]
    return out
