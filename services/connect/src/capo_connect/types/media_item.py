"""Generated from Smithy shape ``com.amazonaws.connect#MediaItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.media_source
    import capo_connect.types.media_type


class MediaItem(TypedDict, closed=True):
    type: NotRequired["capo_connect.types.media_type.MediaType"]
    """<p>The type of media. Valid values are: <code>IMAGE_LOGO_FAVICON</code> and <code>IMAGE_LOGO_HORIZONTAL</code>.</p>"""
    source: NotRequired["capo_connect.types.media_source.MediaSource"]
    """<p>The source URL or data for the media asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MediaItem:
    out: MediaItem = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_connect.types.media_type

        out["type"] = capo_connect.types.media_type._deserialize_json(data["Type"])
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    return out
