"""Generated from Smithy shape ``com.amazonaws.firehose#TagDeliveryStreamInputTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.tag

TagDeliveryStreamInputTagList: TypeAlias = list["capo_firehose.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagDeliveryStreamInputTagList) -> list:
    import capo_firehose.types.tag

    out: list = []
    for item in value:
        out.append(capo_firehose.types.tag._serialize_aws_json_1_1(item))
    return out
