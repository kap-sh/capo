"""Generated from Smithy shape ``com.amazonaws.qbusiness#ChatSyncOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.action_review
    import capo_qbusiness.types.attachments_output
    import capo_qbusiness.types.auth_challenge_request
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.message_id
    import capo_qbusiness.types.source_attributions
    import capo_qbusiness.types.string


class ChatSyncOutput(TypedDict, closed=True):
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p>The identifier of the Amazon Q Business conversation.</p>"""
    system_message: NotRequired["capo_qbusiness.types.string.String"]
    """<p>An AI-generated message in a conversation.</p>"""
    system_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of an Amazon Q Business AI generated message within the conversation.</p>"""
    user_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of an Amazon Q Business end user text input message within the conversation.</p>"""
    action_review: NotRequired["capo_qbusiness.types.action_review.ActionReview"]
    """<p>A request from Amazon Q Business to the end user for information Amazon Q Business needs to successfully complete a requested plugin action.</p>"""
    auth_challenge_request: NotRequired[
        "capo_qbusiness.types.auth_challenge_request.AuthChallengeRequest"
    ]
    """<p>An authentication verification event activated by an end user request to use a custom plugin.</p>"""
    source_attributions: NotRequired[
        "capo_qbusiness.types.source_attributions.SourceAttributions"
    ]
    """<p>The source documents used to generate the conversation response.</p>"""
    failed_attachments: NotRequired[
        "capo_qbusiness.types.attachments_output.AttachmentsOutput"
    ]
    """<p>A list of files which failed to upload during chat.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChatSyncOutput:
    out: ChatSyncOutput = {}  # type: ignore[typeddict-item]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("systemMessage") is not None:
        out["system_message"] = data["systemMessage"]
    if data.get("systemMessageId") is not None:
        out["system_message_id"] = data["systemMessageId"]
    if data.get("userMessageId") is not None:
        out["user_message_id"] = data["userMessageId"]
    if data.get("actionReview") is not None:
        import capo_qbusiness.types.action_review

        out["action_review"] = capo_qbusiness.types.action_review._deserialize_json(
            data["actionReview"]
        )
    if data.get("authChallengeRequest") is not None:
        import capo_qbusiness.types.auth_challenge_request

        out["auth_challenge_request"] = (
            capo_qbusiness.types.auth_challenge_request._deserialize_json(
                data["authChallengeRequest"]
            )
        )
    if data.get("sourceAttributions") is not None:
        import capo_qbusiness.types.source_attributions

        out["source_attributions"] = (
            capo_qbusiness.types.source_attributions._deserialize_json(
                data["sourceAttributions"]
            )
        )
    if data.get("failedAttachments") is not None:
        import capo_qbusiness.types.attachments_output

        out["failed_attachments"] = (
            capo_qbusiness.types.attachments_output._deserialize_json(
                data["failedAttachments"]
            )
        )
    return out
