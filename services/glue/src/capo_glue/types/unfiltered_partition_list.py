"""Generated from Smithy shape ``com.amazonaws.glue#UnfilteredPartitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.unfiltered_partition

UnfilteredPartitionList: TypeAlias = list[
    "capo_glue.types.unfiltered_partition.UnfilteredPartition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnfilteredPartitionList:
    import capo_glue.types.unfiltered_partition

    out: UnfilteredPartitionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.unfiltered_partition._deserialize_aws_json_1_1(item))
    return out
