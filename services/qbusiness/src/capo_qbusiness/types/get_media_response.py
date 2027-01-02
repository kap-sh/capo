"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetMediaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.blob
    import capo_qbusiness.types.string


class GetMediaResponse(TypedDict, closed=True):
    media_bytes: NotRequired["capo_qbusiness.types.blob.Blob"]
    """<p>The base64-encoded bytes of the media object.</p>"""
    media_mime_type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The MIME type of the media object (image/png).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMediaResponse:
    out: GetMediaResponse = {}  # type: ignore[typeddict-item]
    if data.get("mediaBytes") is not None:
        import capo_qbusiness.types.blob

        out["media_bytes"] = capo_qbusiness.types.blob._deserialize_json(
            data["mediaBytes"]
        )
    if data.get("mediaMimeType") is not None:
        out["media_mime_type"] = data["mediaMimeType"]
    return out
