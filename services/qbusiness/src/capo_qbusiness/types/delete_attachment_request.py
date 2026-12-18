"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.attachment_id
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.user_id


class DeleteAttachmentRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier for the Amazon Q Business application environment.</p>"""
    conversation_id: "capo_qbusiness.types.conversation_id.ConversationId"
    """<p>The unique identifier of the conversation.</p>"""
    attachment_id: "capo_qbusiness.types.attachment_id.AttachmentId"
    """<p>The unique identifier for the attachment.</p>"""
    user_id: NotRequired["capo_qbusiness.types.user_id.UserId"]
    """<p>The unique identifier of the user involved in the conversation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAttachmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAttachmentRequest:
    out: DeleteAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    else:
        out["conversation_id"] = ""
    if data.get("attachmentId") is not None:
        out["attachment_id"] = data["attachmentId"]
    else:
        out["attachment_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
