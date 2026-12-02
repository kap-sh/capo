"""Generated from Smithy shape ``com.amazonaws.workspaces#ResourceOwnerType``."""

from typing import Literal, TypeAlias, cast

ResourceOwnerType: TypeAlias = Literal[
    "SELF",
    "AMAZON",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ResourceOwnerType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ResourceOwnerType:
    return cast(ResourceOwnerType, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceOwnerType) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceOwnerType:
    return cast(ResourceOwnerType, data)
