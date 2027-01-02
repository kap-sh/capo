"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#PartitionKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.partition_key

PartitionKeyList: TypeAlias = list[
    "capo_timestream_write.types.partition_key.PartitionKey"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PartitionKeyList) -> list:
    import capo_timestream_write.types.partition_key

    out: list = []
    for item in value:
        out.append(
            capo_timestream_write.types.partition_key._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> PartitionKeyList:
    import capo_timestream_write.types.partition_key

    out: PartitionKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_write.types.partition_key._deserialize_aws_json_1_0(item)
        )
    return out
