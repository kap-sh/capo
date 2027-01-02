"""Generated from Smithy shape ``com.amazonaws.medialive#LinkedChannelSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.follower_channel_settings
    import capo_medialive.types.primary_channel_settings


class LinkedChannelSettings(TypedDict, closed=True):
    follower_channel_settings: NotRequired[
        "capo_medialive.types.follower_channel_settings.FollowerChannelSettings"
    ]
    primary_channel_settings: NotRequired[
        "capo_medialive.types.primary_channel_settings.PrimaryChannelSettings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: LinkedChannelSettings) -> dict:
    out: dict = {}
    if "follower_channel_settings" in value:
        import capo_medialive.types.follower_channel_settings

        out["followerChannelSettings"] = (
            capo_medialive.types.follower_channel_settings._serialize_json(
                value["follower_channel_settings"]
            )
        )
    if "primary_channel_settings" in value:
        import capo_medialive.types.primary_channel_settings

        out["primaryChannelSettings"] = (
            capo_medialive.types.primary_channel_settings._serialize_json(
                value["primary_channel_settings"]
            )
        )
    return out
