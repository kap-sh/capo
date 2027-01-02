"""Generated from Smithy shape ``com.amazonaws.glue#PartitionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_error

PartitionErrors: TypeAlias = list["capo_glue.types.partition_error.PartitionError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartitionErrors:
    import capo_glue.types.partition_error

    out: PartitionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.partition_error._deserialize_aws_json_1_1(item))
    return out
