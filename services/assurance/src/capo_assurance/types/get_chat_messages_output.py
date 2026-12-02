"""Generated from Smithy shape ``com.amazonaws.assurance#GetChatMessagesOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_message_list
    import capo_assurance.types.pagination_token


class GetChatMessagesOutput(TypedDict, closed=True):
    messages: "capo_assurance.types.chat_message_list.ChatMessageList"
    """<p>The list of chat messages in chronological order.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetChatMessagesOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.chat_message_list

    out["messages"] = capo_assurance.types.chat_message_list.serialize_cbor(
        value["messages"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> GetChatMessagesOutput:
    out: GetChatMessagesOutput = {}  # type: ignore[typeddict-item]
    if data.get("messages") is not None:
        import capo_assurance.types.chat_message_list

        out["messages"] = capo_assurance.types.chat_message_list.deserialize_cbor(
            data["messages"]
        )
    else:
        out["messages"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: GetChatMessagesOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "messages" in value:
        import capo_assurance.types.chat_message_list

        out["messages"] = capo_assurance.types.chat_message_list.redact_sensitive(
            value["messages"]
        )
    return out
