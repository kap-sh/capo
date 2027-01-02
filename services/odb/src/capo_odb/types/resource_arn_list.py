"""Generated from Smithy shape ``com.amazonaws.odb#ResourceArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.resource_arn

ResourceArnList: TypeAlias = list["capo_odb.types.resource_arn.ResourceArn"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceArnList:
    return [item for item in data if item is not None]
