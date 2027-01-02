"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FirewallType``."""

from typing import Literal, TypeAlias

FirewallType: TypeAlias = Literal[
    "FIREWALL",
    "IGW_FIREWALL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FirewallType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FirewallType) -> str:
    return value
