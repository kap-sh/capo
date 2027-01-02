"""Generated from Smithy shape ``com.amazonaws.directconnect#ResourceArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.resource_arn

ResourceArnList: TypeAlias = list["capo_direct_connect.types.resource_arn.ResourceArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceArnList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceArnList) -> list:
    return list(value)
