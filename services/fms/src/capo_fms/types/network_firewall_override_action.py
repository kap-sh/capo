"""Generated from Smithy shape ``com.amazonaws.fms#NetworkFirewallOverrideAction``."""

from typing import Literal, TypeAlias, cast

NetworkFirewallOverrideAction: TypeAlias = Literal["DROP_TO_ALERT",]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> NetworkFirewallOverrideAction:
    return cast(NetworkFirewallOverrideAction, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> NetworkFirewallOverrideAction:
    return cast(NetworkFirewallOverrideAction, data)
