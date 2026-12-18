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
def serialize_json(value: DeleteConversationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteConversationRequest:
    out: DeleteConversationRequest = {}  # type: ignore[typeddict-item]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    else:
        out["conversation_id"] = ""
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    return out
