"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.tag

TagList: TypeAlias = list["capo_partnercentral_channel.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagList) -> list:
    import capo_partnercentral_channel.types.tag

    out: list = []
    for item in value:
        out.append(capo_partnercentral_channel.types.tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> TagList:
    import capo_partnercentral_channel.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_channel.types.tag._deserialize_aws_json_1_0(item)
        )
    return out
