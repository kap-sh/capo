"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListAttachmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_list
    import capo_networkmanager.types.next_token


class ListAttachmentsResponse(TypedDict, closed=True):
    attachments: NotRequired["capo_networkmanager.types.attachment_list.AttachmentList"]
    """<p>Describes the list of attachments.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachmentsResponse:
    out: ListAttachmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attachments") is not None:
        import capo_networkmanager.types.attachment_list

        out["attachments"] = (
            capo_networkmanager.types.attachment_list._deserialize_json(
                data["Attachments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
