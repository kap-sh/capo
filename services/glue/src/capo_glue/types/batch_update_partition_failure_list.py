"""Generated from Smithy shape ``com.amazonaws.glue#BatchUpdatePartitionFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_update_partition_failure_entry

BatchUpdatePartitionFailureList: TypeAlias = list[
    "capo_glue.types.batch_update_partition_failure_entry.BatchUpdatePartitionFailureEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchUpdatePartitionFailureList:
    import capo_glue.types.batch_update_partition_failure_entry

    out: BatchUpdatePartitionFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.batch_update_partition_failure_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
