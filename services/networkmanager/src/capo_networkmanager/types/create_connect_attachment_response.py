"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateConnectAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_attachment


class CreateConnectAttachmentResponse(TypedDict, closed=True):
    connect_attachment: NotRequired[
        "capo_networkmanager.types.connect_attachment.ConnectAttachment"
    ]
    """<p>The response to a Connect attachment request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectAttachmentResponse:
    out: CreateConnectAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectAttachment") is not None:
        import capo_networkmanager.types.connect_attachment

        out["connect_attachment"] = (
            capo_networkmanager.types.connect_attachment._deserialize_json(
                data["ConnectAttachment"]
            )
        )
    return out
