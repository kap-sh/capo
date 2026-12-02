"""Generated from Smithy shape ``com.amazonaws.assurance#ChatEventStream``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance._iter import AnyIterator
from capo_assurance.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_assurance.types.chat_chunk_event
    import capo_assurance.types.chat_error_event
    import capo_assurance.types.chat_response_event
    import capo_assurance.types.chat_tool_call_event


class ChatEventStreamChunkMember(TypedDict, closed=True):
    chunk: "capo_assurance.types.chat_chunk_event.ChatChunkEvent"


class ChatEventStreamToolCallMember(TypedDict, closed=True):
    toolCall: "capo_assurance.types.chat_tool_call_event.ChatToolCallEvent"


class ChatEventStreamResponseMember(TypedDict, closed=True):
    response: "capo_assurance.types.chat_response_event.ChatResponseEvent"


class ChatEventStreamErrorMember(TypedDict, closed=True):
    error: "capo_assurance.types.chat_error_event.ChatErrorEvent"


_ChatEventStream: TypeAlias = (
    ChatEventStreamChunkMember
    | ChatEventStreamToolCallMember
    | ChatEventStreamResponseMember
    | ChatEventStreamErrorMember
    | UnknownEvent
)
ChatEventStream: TypeAlias = AnyIterator[_ChatEventStream]
