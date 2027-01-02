"""Generated from Smithy shape ``com.amazonaws.shield#ResourceArnFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.resource_arn

ResourceArnFilterList: TypeAlias = list["capo_shield.types.resource_arn.ResourceArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceArnFilterList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceArnFilterList) -> list:
    return list(value)
