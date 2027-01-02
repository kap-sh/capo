"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeLinkedChannelSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.describe_follower_channel_settings
    import capo_medialive.types.describe_primary_channel_settings


class DescribeLinkedChannelSettings(TypedDict, closed=True):
    follower_channel_settings: NotRequired[
        "capo_medialive.types.describe_follower_channel_settings.DescribeFollowerChannelSettings"
    ]
    primary_channel_settings: NotRequired[
        "capo_medialive.types.describe_primary_channel_settings.DescribePrimaryChannelSettings"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeLinkedChannelSettings:
    out: DescribeLinkedChannelSettings = {}  # type: ignore[typeddict-item]
    if data.get("followerChannelSettings") is not None:
        import capo_medialive.types.describe_follower_channel_settings

        out["follower_channel_settings"] = (
            capo_medialive.types.describe_follower_channel_settings._deserialize_json(
                data["followerChannelSettings"]
            )
        )
    if data.get("primaryChannelSettings") is not None:
        import capo_medialive.types.describe_primary_channel_settings

        out["primary_channel_settings"] = (
            capo_medialive.types.describe_primary_channel_settings._deserialize_json(
                data["primaryChannelSettings"]
            )
        )
    return out
