"""Generated from Smithy shape ``com.amazonaws.qbusiness#ImageSourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.media_id
    import capo_qbusiness.types.string


class ImageSourceDetails(TypedDict, closed=True):
    media_id: NotRequired["capo_qbusiness.types.media_id.MediaId"]
    """<p>Unique identifier for the image file.</p>"""
    media_mime_type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The MIME type of the image file.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageSourceDetails:
    out: ImageSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("mediaId") is not None:
        out["media_id"] = data["mediaId"]
    if data.get("mediaMimeType") is not None:
        out["media_mime_type"] = data["mediaMimeType"]
    return out
