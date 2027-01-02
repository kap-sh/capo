"""Generated from Smithy shape ``com.amazonaws.support#AttachmentDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.attachment_id
    import capo_support.types.file_name


class AttachmentDetails(TypedDict, closed=True):
    attachment_id: NotRequired["capo_support.types.attachment_id.AttachmentId"]
    """<p>The ID of the attachment.</p>"""
    file_name: NotRequired["capo_support.types.file_name.FileName"]
    """<p>The file name of the attachment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AttachmentDetails:
    out: AttachmentDetails = {}  # type: ignore[typeddict-item]
    if data.get("attachmentId") is not None:
        out["attachment_id"] = data["attachmentId"]
    if data.get("fileName") is not None:
        out["file_name"] = data["fileName"]
    return out
