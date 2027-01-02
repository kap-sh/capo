"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FirewallStatusValue``."""

from typing import Literal, TypeAlias, cast

FirewallStatusValue: TypeAlias = Literal[
    "PROVISIONING",
    "DELETING",
    "READY",
    "FAILED",
    "STANDBY",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> FirewallStatusValue:
    return cast(FirewallStatusValue, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> FirewallStatusValue:
    return cast(FirewallStatusValue, data)
