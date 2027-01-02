"""Generated from Smithy shape ``com.amazonaws.support#AddAttachmentsToSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.attachment_set_id
    import capo_support.types.expiry_time


class AddAttachmentsToSetResponse(TypedDict, closed=True):
    attachment_set_id: NotRequired[
        "capo_support.types.attachment_set_id.AttachmentSetId"
    ]
    """<p>The ID of the attachment set. If an <code>attachmentSetId</code> was not specified, a new attachment set is created, and the ID of the set is returned in the response. If an <code>attachmentSetId</code> was specified, the attachments are added to the specified set, if it exists.</p>"""
    expiry_time: NotRequired["capo_support.types.expiry_time.ExpiryTime"]
    """<p>The time and date when the attachment set expires.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddAttachmentsToSetResponse:
    out: AddAttachmentsToSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("attachmentSetId") is not None:
        out["attachment_set_id"] = data["attachmentSetId"]
    if data.get("expiryTime") is not None:
        out["expiry_time"] = data["expiryTime"]
    return out
