"""Generated from Smithy shape ``com.amazonaws.supportapp#slackChannelConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support_app.types.slack_channel_configuration

slackChannelConfigurationList: TypeAlias = list[
    "capo_support_app.types.slack_channel_configuration.SlackChannelConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> slackChannelConfigurationList:
    import capo_support_app.types.slack_channel_configuration

    out: slackChannelConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support_app.types.slack_channel_configuration._deserialize_json(item)
        )
    return out
