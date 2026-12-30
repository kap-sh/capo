"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ResourceType``."""

from typing import Literal, TypeAlias

ResourceType: TypeAlias = Literal[
    "SecurityGroup",
    "VPC",
    "Subnet",
    "TGWAttachment",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ResourceType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceType) -> str:
    return value
