"""Generated from Smithy shape ``com.amazonaws.fms#AWSRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.aws_region

AWSRegionList: TypeAlias = list["capo_fms.types.aws_region.AWSRegion"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AWSRegionList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AWSRegionList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AWSRegionList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> AWSRegionList:
    return [item for item in data if item is not None]
