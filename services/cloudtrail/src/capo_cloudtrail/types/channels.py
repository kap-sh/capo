"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Channels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.channel

Channels: TypeAlias = list["capo_cloudtrail.types.channel.Channel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Channels:
    import capo_cloudtrail.types.channel

    out: Channels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.channel._deserialize_aws_json_1_1(item))
    return out
