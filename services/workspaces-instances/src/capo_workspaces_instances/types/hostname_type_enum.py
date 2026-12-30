"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#HostnameTypeEnum``."""

from typing import Literal, TypeAlias

HostnameTypeEnum: TypeAlias = Literal[
    "ip-name",
    "resource-name",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: HostnameTypeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: HostnameTypeEnum) -> str:
    return value
