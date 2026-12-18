"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListAttachmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.max_results_integer_for_list_attachments
    import capo_qbusiness.types.next_token
    import capo_qbusiness.types.user_id


class ListAttachmentsRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier for the Amazon Q Business application.</p>"""
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p>The unique identifier of the Amazon Q Business web experience conversation.</p>"""
    user_id: NotRequired["capo_qbusiness.types.user_id.UserId"]
    """<p>The unique identifier of the user involved in the Amazon Q Business web experience conversation.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the number of attachments returned exceeds <code>maxResults</code>, Amazon Q Business returns a next token as a pagination token to retrieve the next set of attachments.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_attachments.MaxResultsIntegerForListAttachments"
    ]
    """<p>The maximum number of attachements to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAttachmentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAttachmentsRequest:
    out: ListAttachmentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
