"""Generated from Smithy shape ``com.amazonaws.medialive#FollowerChannelSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.linked_channel_type


class FollowerChannelSettings(TypedDict, closed=True):
    linked_channel_type: NotRequired[
        "capo_medialive.types.linked_channel_type.LinkedChannelType"
    ]
    """Specifies this as a follower channel"""
    primary_channel_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the primary channel to follow"""


# --- restJson1 ser/de ---
def _serialize_json(value: FollowerChannelSettings) -> dict:
    out: dict = {}
    if "linked_channel_type" in value:
        import capo_medialive.types.linked_channel_type

        out["linkedChannelType"] = (
            capo_medialive.types.linked_channel_type._serialize_json(
                value["linked_channel_type"]
            )
        )
    if "primary_channel_arn" in value:
        out["primaryChannelArn"] = value["primary_channel_arn"]
    return out
