"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeletePartitionValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_value_list

BatchDeletePartitionValueList: TypeAlias = list[
    "capo_glue.types.partition_value_list.PartitionValueList"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDeletePartitionValueList) -> list:
    import capo_glue.types.partition_value_list

    out: list = []
    for item in value:
        out.append(capo_glue.types.partition_value_list._serialize_aws_json_1_1(item))
    return out
