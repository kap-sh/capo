"""Generated from Smithy shape ``com.amazonaws.qbusiness#PutFeedbackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.message_usefulness_feedback
    import capo_qbusiness.types.system_message_id
    import capo_qbusiness.types.timestamp
    import capo_qbusiness.types.user_id


class PutFeedbackRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application associated with the feedback.</p>"""
    user_id: NotRequired["capo_qbusiness.types.user_id.UserId"]
    """<p>The identifier of the user giving the feedback.</p>"""
    conversation_id: "capo_qbusiness.types.conversation_id.ConversationId"
    """<p>The identifier of the conversation the feedback is attached to.</p>"""
    message_id: "capo_qbusiness.types.system_message_id.SystemMessageId"
    """<p>The identifier of the chat message that the feedback was given for.</p>"""
    message_copied_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp for when the feedback was recorded.</p>"""
    message_usefulness: NotRequired[
        "capo_qbusiness.types.message_usefulness_feedback.MessageUsefulnessFeedback"
    ]
    """<p>The feedback usefulness value given by the user to the chat message.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutFeedbackRequest) -> dict:
    out: dict = {}
    if "message_copied_at" in value:
        import capo_qbusiness.types.timestamp

        out["messageCopiedAt"] = capo_qbusiness.types.timestamp.serialize_json(
            value["message_copied_at"]
        )
    if "message_usefulness" in value:
        import capo_qbusiness.types.message_usefulness_feedback

        out["messageUsefulness"] = (
            capo_qbusiness.types.message_usefulness_feedback.serialize_json(
                value["message_usefulness"]
            )
        )
    return out


def deserialize_json(data: dict) -> PutFeedbackRequest:
    out: PutFeedbackRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    else:
        out["conversation_id"] = ""
    if data.get("messageId") is not None:
        out["message_id"] = data["messageId"]
    else:
        out["message_id"] = ""
    if data.get("messageCopiedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["message_copied_at"] = capo_qbusiness.types.timestamp.deserialize_json(
            data["messageCopiedAt"]
        )
    if data.get("messageUsefulness") is not None:
        import capo_qbusiness.types.message_usefulness_feedback

        out["message_usefulness"] = (
            capo_qbusiness.types.message_usefulness_feedback.deserialize_json(
                data["messageUsefulness"]
            )
        )
    return out
