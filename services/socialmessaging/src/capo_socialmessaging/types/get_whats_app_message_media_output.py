"""Generated from Smithy shape ``com.amazonaws.socialmessaging#GetWhatsAppMessageMediaOutput``."""

from typing_extensions import NotRequired, TypedDict


class GetWhatsAppMessageMediaOutput(TypedDict, closed=True):
    mime_type: NotRequired["str"]
    """<p>The MIME type of the media.</p>"""
    file_size: NotRequired["int"]
    """<p>The size of the media file, in KB.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWhatsAppMessageMediaOutput:
    out: GetWhatsAppMessageMediaOutput = {}  # type: ignore[typeddict-item]
    if data.get("mimeType") is not None:
        out["mime_type"] = data["mimeType"]
    if data.get("fileSize") is not None:
        out["file_size"] = data["fileSize"]
    return out
