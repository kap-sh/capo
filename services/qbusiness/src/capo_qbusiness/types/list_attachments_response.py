"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListAttachmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.attachment_list
    import capo_qbusiness.types.next_token


class ListAttachmentsResponse(TypedDict, closed=True):
    attachments: NotRequired["capo_qbusiness.types.attachment_list.AttachmentList"]
    """<p>An array of information on one or more attachments.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of attachments.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachmentsResponse:
    out: ListAttachmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("attachments") is not None:
        import capo_qbusiness.types.attachment_list

        out["attachments"] = capo_qbusiness.types.attachment_list._deserialize_json(
            data["attachments"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
