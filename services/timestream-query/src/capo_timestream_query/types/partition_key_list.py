"""Generated from Smithy shape ``com.amazonaws.timestreamquery#PartitionKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.partition_key

PartitionKeyList: TypeAlias = list[
    "capo_timestream_query.types.partition_key.PartitionKey"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PartitionKeyList:
    return [item for item in data if item is not None]
