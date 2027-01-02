"""Generated from Smithy shape ``com.amazonaws.glue#BackfillErroredPartitionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_value_list

BackfillErroredPartitionsList: TypeAlias = list[
    "capo_glue.types.partition_value_list.PartitionValueList"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BackfillErroredPartitionsList:
    import capo_glue.types.partition_value_list

    out: BackfillErroredPartitionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.partition_value_list._deserialize_aws_json_1_1(item))
    return out
