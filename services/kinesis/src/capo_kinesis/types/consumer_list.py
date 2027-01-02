"""Generated from Smithy shape ``com.amazonaws.kinesis#ConsumerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.consumer

ConsumerList: TypeAlias = list["capo_kinesis.types.consumer.Consumer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConsumerList:
    import capo_kinesis.types.consumer

    out: ConsumerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.consumer._deserialize_aws_json_1_1(item))
    return out
