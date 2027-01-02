"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ResourceType``."""

from typing import Literal, TypeAlias, cast

"""The resource a usage limit applies to."""
ResourceType: TypeAlias = Literal["CREDIT",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ResourceType:
    return cast(ResourceType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceType) -> str:
    return value


def _deserialize_cbor(data: str) -> ResourceType:
    return cast(ResourceType, data)
