"""Generated from Smithy shape ``com.amazonaws.cloudhsm#PartitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm.types.partition_arn

PartitionList: TypeAlias = list["capo_cloudhsm.types.partition_arn.PartitionArn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartitionList:
    return [item for item in data if item is not None]
