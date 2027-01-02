"""Generated from Smithy shape ``com.amazonaws.chatbot#SlackChannelConfigurationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chatbot.types.slack_channel_configuration

SlackChannelConfigurationList: TypeAlias = list[
    "capo_chatbot.types.slack_channel_configuration.SlackChannelConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SlackChannelConfigurationList:
    import capo_chatbot.types.slack_channel_configuration

    out: SlackChannelConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chatbot.types.slack_channel_configuration._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SlackChannelConfigurationList) -> list[Any]:
    import capo_chatbot.types.slack_channel_configuration

    return [
        capo_chatbot.types.slack_channel_configuration._redact_sensitive(item)
        for item in value
    ]
