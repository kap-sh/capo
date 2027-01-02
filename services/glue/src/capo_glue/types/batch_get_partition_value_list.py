"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetPartitionValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_value_list

BatchGetPartitionValueList: TypeAlias = list[
    "capo_glue.types.partition_value_list.PartitionValueList"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetPartitionValueList) -> list:
    import capo_glue.types.partition_value_list

    out: list = []
    for item in value:
        out.append(capo_glue.types.partition_value_list._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> BatchGetPartitionValueList:
    import capo_glue.types.partition_value_list

    out: BatchGetPartitionValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.partition_value_list._deserialize_aws_json_1_1(item))
    return out
