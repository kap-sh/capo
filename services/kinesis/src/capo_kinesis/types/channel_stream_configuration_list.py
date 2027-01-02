"""Generated from Smithy shape ``com.amazonaws.kinesis#ChannelStreamConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.channel_stream_configuration

ChannelStreamConfigurationList: TypeAlias = list[
    "capo_kinesis.types.channel_stream_configuration.ChannelStreamConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChannelStreamConfigurationList) -> list:
    import capo_kinesis.types.channel_stream_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kinesis.types.channel_stream_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out
