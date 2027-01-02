"""Generated from Smithy shape ``com.amazonaws.textract#ResourceOwner``."""

from typing import Literal, TypeAlias, cast

ResourceOwner: TypeAlias = Literal[
    "ACCOUNT",
    "SERVICE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceOwner) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ResourceOwner:
    return cast(ResourceOwner, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceOwner) -> str:
    return value


def _deserialize_cbor(data: str) -> ResourceOwner:
    return cast(ResourceOwner, data)
