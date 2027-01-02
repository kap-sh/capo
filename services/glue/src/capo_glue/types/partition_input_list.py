"""Generated from Smithy shape ``com.amazonaws.glue#PartitionInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_input

PartitionInputList: TypeAlias = list["capo_glue.types.partition_input.PartitionInput"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PartitionInputList) -> list:
    import capo_glue.types.partition_input

    out: list = []
    for item in value:
        out.append(capo_glue.types.partition_input._serialize_aws_json_1_1(item))
    return out
