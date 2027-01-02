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
def _serialize_json(value: DeleteAttachmentRequest) -> dict:
    out: dict = {}
    return out
