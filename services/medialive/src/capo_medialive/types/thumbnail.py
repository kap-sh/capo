"""Generated from Smithy shape ``com.amazonaws.medialive#Thumbnail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.thumbnail_type


class Thumbnail(TypedDict, closed=True):
    body: NotRequired["capo_medialive.types.__string.__string"]
    """The binary data for the latest thumbnail."""
    content_type: NotRequired["capo_medialive.types.__string.__string"]
    """The content type for the latest thumbnail."""
    thumbnail_type: NotRequired["capo_medialive.types.thumbnail_type.ThumbnailType"]
    """Thumbnail Type"""
    time_stamp: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """Time stamp for the latest thumbnail."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Thumbnail:
    out: Thumbnail = {}  # type: ignore[typeddict-item]
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("contentType") is not None:
        out["content_type"] = data["contentType"]
    if data.get("thumbnailType") is not None:
        import capo_medialive.types.thumbnail_type

        out["thumbnail_type"] = capo_medialive.types.thumbnail_type._deserialize_json(
            data["thumbnailType"]
        )
    if data.get("timeStamp") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["time_stamp"] = capo_medialive.types.__timestamp_iso8601._deserialize_json(
            data["timeStamp"]
        )
    return out
