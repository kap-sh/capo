"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment


class DeleteAttachmentResponse(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    """<p>Information about the deleted attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAttachmentResponse:
    out: DeleteAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment._deserialize_json(
            data["Attachment"]
        )
    return out
