"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListMessagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.messages
    import capo_qbusiness.types.next_token


class ListMessagesResponse(TypedDict, closed=True):
    messages: NotRequired["capo_qbusiness.types.messages.Messages"]
    """<p>An array of information on one or more messages.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMessagesResponse:
    out: ListMessagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("messages") is not None:
        import capo_qbusiness.types.messages

        out["messages"] = capo_qbusiness.types.messages._deserialize_json(
            data["messages"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
