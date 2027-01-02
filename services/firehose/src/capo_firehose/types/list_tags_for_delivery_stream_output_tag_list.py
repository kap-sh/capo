"""Generated from Smithy shape ``com.amazonaws.firehose#ListTagsForDeliveryStreamOutputTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.tag

ListTagsForDeliveryStreamOutputTagList: TypeAlias = list["capo_firehose.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListTagsForDeliveryStreamOutputTagList:
    import capo_firehose.types.tag

    out: ListTagsForDeliveryStreamOutputTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_firehose.types.tag._deserialize_aws_json_1_1(item))
    return out
