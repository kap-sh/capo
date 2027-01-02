"""Generated from Smithy shape ``com.amazonaws.qbusiness#ChatResponseConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.chat_response_configuration

ChatResponseConfigurations: TypeAlias = list[
    "capo_qbusiness.types.chat_response_configuration.ChatResponseConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChatResponseConfigurations:
    import capo_qbusiness.types.chat_response_configuration

    out: ChatResponseConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qbusiness.types.chat_response_configuration._deserialize_json(item)
        )
    return out
