"""Generated from Smithy shape ``com.amazonaws.kinesis#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.tag

TagList: TypeAlias = list["capo_kinesis.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TagList:
    import capo_kinesis.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.tag._deserialize_aws_json_1_1(item))
    return out
