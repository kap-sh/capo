"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.attachment_id
    import capo_networkmanager.types.connect_attachment_options


class ConnectAttachment(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    """<p>The attachment details.</p>"""
    transport_attachment_id: NotRequired[
        "capo_networkmanager.types.attachment_id.AttachmentId"
    ]
    """<p>The ID of the transport attachment.</p>"""
    options: NotRequired[
        "capo_networkmanager.types.connect_attachment_options.ConnectAttachmentOptions"
    ]
    """<p>Options for connecting an attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectAttachment:
    out: ConnectAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment._deserialize_json(
            data["Attachment"]
        )
    if data.get("TransportAttachmentId") is not None:
        out["transport_attachment_id"] = data["TransportAttachmentId"]
    if data.get("Options") is not None:
        import capo_networkmanager.types.connect_attachment_options

        out["options"] = (
            capo_networkmanager.types.connect_attachment_options._deserialize_json(
                data["Options"]
            )
        )
    return out
