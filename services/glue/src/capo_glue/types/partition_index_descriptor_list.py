"""Generated from Smithy shape ``com.amazonaws.glue#PartitionIndexDescriptorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.partition_index_descriptor

PartitionIndexDescriptorList: TypeAlias = list[
    "capo_glue.types.partition_index_descriptor.PartitionIndexDescriptor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartitionIndexDescriptorList:
    import capo_glue.types.partition_index_descriptor

    out: PartitionIndexDescriptorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.partition_index_descriptor._deserialize_aws_json_1_1(item)
        )
    return out
