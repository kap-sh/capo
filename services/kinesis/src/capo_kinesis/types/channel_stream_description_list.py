"""Generated from Smithy shape ``com.amazonaws.kinesis#ChannelStreamDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.channel_stream_description

ChannelStreamDescriptionList: TypeAlias = list[
    "capo_kinesis.types.channel_stream_description.ChannelStreamDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ChannelStreamDescriptionList:
    import capo_kinesis.types.channel_stream_description

    out: ChannelStreamDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis.types.channel_stream_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
