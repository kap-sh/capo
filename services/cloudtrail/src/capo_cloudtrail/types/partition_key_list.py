"""Generated from Smithy shape ``com.amazonaws.cloudtrail#PartitionKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.partition_key

PartitionKeyList: TypeAlias = list["capo_cloudtrail.types.partition_key.PartitionKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartitionKeyList:
    import capo_cloudtrail.types.partition_key

    out: PartitionKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.partition_key._deserialize_aws_json_1_1(item))
    return out
