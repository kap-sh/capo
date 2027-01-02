"""Generated from Smithy shape ``com.amazonaws.chatbot#CreateTeamsChannelConfigurationResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.teams_channel_configuration


class CreateTeamsChannelConfigurationResult(TypedDict, closed=True):
    channel_configuration: NotRequired[
        "capo_chatbot.types.teams_channel_configuration.TeamsChannelConfiguration"
    ]
    """<p>The configuration for a Microsoft Teams channel configured with AWS Chatbot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTeamsChannelConfigurationResult:
    out: CreateTeamsChannelConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("ChannelConfiguration") is not None:
        import capo_chatbot.types.teams_channel_configuration

        out["channel_configuration"] = (
            capo_chatbot.types.teams_channel_configuration._deserialize_json(
                data["ChannelConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: CreateTeamsChannelConfigurationResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_configuration" in value:
        import capo_chatbot.types.teams_channel_configuration

        out["channel_configuration"] = (
            capo_chatbot.types.teams_channel_configuration._redact_sensitive(
                value["channel_configuration"]
            )
        )
    return out
