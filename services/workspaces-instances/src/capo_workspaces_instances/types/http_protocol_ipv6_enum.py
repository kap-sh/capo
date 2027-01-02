"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#HttpProtocolIpv6Enum``."""

from typing import Literal, TypeAlias

HttpProtocolIpv6Enum: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: HttpProtocolIpv6Enum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HttpProtocolIpv6Enum) -> str:
    return value
