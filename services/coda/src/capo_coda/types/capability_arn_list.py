"""Generated from Smithy shape ``com.amazonaws.coda#CapabilityArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.capability_arn

CapabilityArnList: TypeAlias = list["capo_coda.types.capability_arn.CapabilityArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CapabilityArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> CapabilityArnList:
    return [item for item in data if item is not None]
