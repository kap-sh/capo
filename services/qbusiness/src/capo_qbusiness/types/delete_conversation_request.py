"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteConversationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.user_id


class DeleteConversationRequest(TypedDict, closed=True):
    conversation_id: "capo_qbusiness.types.conversation_id.ConversationId"
    """<p>The identifier of the Amazon Q Business web experience conversation being deleted.</p>"""
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application associated with the conversation.</p>"""
    user_id: NotRequired["capo_qbusiness.types.user_id.UserId"]
    """<p>The identifier of the user who is deleting the conversation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConversationRequest) -> dict:
    out: dict = {}
    return out
