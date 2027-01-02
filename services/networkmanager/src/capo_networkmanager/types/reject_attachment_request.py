"""Generated from Smithy shape ``com.amazonaws.networkmanager#RejectAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id


class RejectAttachmentRequest(TypedDict, closed=True):
    attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId"
    """<p>The ID of the attachment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RejectAttachmentRequest) -> dict:
    out: dict = {}
    return out
