"""Generated from Smithy shape ``com.amazonaws.networkfirewall#EnforcementMode``."""

from typing import Literal, TypeAlias, cast

EnforcementMode: TypeAlias = Literal["POLICY_CONTROLLED",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EnforcementMode) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> EnforcementMode:
    return cast(EnforcementMode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnforcementMode) -> str:
    return value


def deserialize_cbor(data: str) -> EnforcementMode:
    return cast(EnforcementMode, data)
