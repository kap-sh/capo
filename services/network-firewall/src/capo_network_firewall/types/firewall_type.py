"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FirewallType``."""

from typing import Literal, TypeAlias, cast

FirewallType: TypeAlias = Literal[
    "FIREWALL",
    "IGW_FIREWALL",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FirewallType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> FirewallType:
    return cast(FirewallType, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FirewallType) -> str:
    return value


def deserialize_cbor(data: str) -> FirewallType:
    return cast(FirewallType, data)
