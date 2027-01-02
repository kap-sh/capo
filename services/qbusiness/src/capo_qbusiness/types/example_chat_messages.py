"""Generated from Smithy shape ``com.amazonaws.qbusiness#ExampleChatMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.example_chat_message

ExampleChatMessages: TypeAlias = list[
    "capo_qbusiness.types.example_chat_message.ExampleChatMessage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExampleChatMessages) -> list:
    return list(value)


def _deserialize_json(data: list) -> ExampleChatMessages:
    return [item for item in data if item is not None]
