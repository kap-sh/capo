"""Generated from Smithy shape ``com.amazonaws.workspaces#EnforcedPolicyErrorCode``."""

from typing import Literal, TypeAlias, cast

EnforcedPolicyErrorCode: TypeAlias = Literal["POLICY_APPLY_FAILED",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EnforcedPolicyErrorCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EnforcedPolicyErrorCode:
    return cast(EnforcedPolicyErrorCode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnforcedPolicyErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> EnforcedPolicyErrorCode:
    return cast(EnforcedPolicyErrorCode, data)
