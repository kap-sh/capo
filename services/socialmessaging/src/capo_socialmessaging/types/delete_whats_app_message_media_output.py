"""Generated from Smithy shape ``com.amazonaws.socialmessaging#DeleteWhatsAppMessageMediaOutput``."""

from typing_extensions import NotRequired, TypedDict


class DeleteWhatsAppMessageMediaOutput(TypedDict, closed=True):
    success: NotRequired["bool"]
    """<p>Success indicator for deleting the media file.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteWhatsAppMessageMediaOutput:
    out: DeleteWhatsAppMessageMediaOutput = {}  # type: ignore[typeddict-item]
    if data.get("success") is not None:
        out["success"] = data["success"]
    return out
