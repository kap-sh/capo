"""Generated from Smithy shape ``com.amazonaws.networkmanager#AcceptAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id


class AcceptAttachmentRequest(TypedDict, closed=True):
    attachment_id: "capo_networkmanager.types.attachment_id.AttachmentId"
    """<p>The ID of the attachment. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AcceptAttachmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> AcceptAttachmentRequest:
    out: AcceptAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentId") is not None:
        out["attachment_id"] = data["AttachmentId"]
    else:
        out["attachment_id"] = ""
    return out
