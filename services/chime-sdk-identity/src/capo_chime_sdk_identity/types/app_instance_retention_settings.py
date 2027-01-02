"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#AppInstanceRetentionSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.channel_retention_settings


class AppInstanceRetentionSettings(TypedDict, closed=True):
    channel_retention_settings: NotRequired[
        "capo_chime_sdk_identity.types.channel_retention_settings.ChannelRetentionSettings"
    ]
    """<p>The length of time in days to retain the messages in a channel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AppInstanceRetentionSettings) -> dict:
    out: dict = {}
    if "channel_retention_settings" in value:
        import capo_chime_sdk_identity.types.channel_retention_settings

        out["ChannelRetentionSettings"] = (
            capo_chime_sdk_identity.types.channel_retention_settings._serialize_json(
                value["channel_retention_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AppInstanceRetentionSettings:
    out: AppInstanceRetentionSettings = {}  # type: ignore[typeddict-item]
    if data.get("ChannelRetentionSettings") is not None:
        import capo_chime_sdk_identity.types.channel_retention_settings

        out["channel_retention_settings"] = (
            capo_chime_sdk_identity.types.channel_retention_settings._deserialize_json(
                data["ChannelRetentionSettings"]
            )
        )
    return out
