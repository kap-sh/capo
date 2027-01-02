"""Generated from Smithy shape ``com.amazonaws.glue#PartitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition

PartitionList: TypeAlias = list["capo_glue.types.partition.Partition"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartitionList:
    import capo_glue.types.partition

    out: PartitionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.partition._deserialize_aws_json_1_1(item))
    return out
