"""Generated from Smithy shape ``com.amazonaws.shield#ResourceArnFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.resource_arn

ResourceArnFilters: TypeAlias = list["capo_shield.types.resource_arn.ResourceArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceArnFilters) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceArnFilters) -> list:
    return list(value)
