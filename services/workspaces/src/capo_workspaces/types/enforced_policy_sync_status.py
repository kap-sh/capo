"""Generated from Smithy shape ``com.amazonaws.workspaces#EnforcedPolicySyncStatus``."""

from typing import Literal, TypeAlias, cast

EnforcedPolicySyncStatus: TypeAlias = Literal[
    "PENDING_UPDATE",
    "IN_SYNC",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EnforcedPolicySyncStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> EnforcedPolicySyncStatus:
    return cast(EnforcedPolicySyncStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnforcedPolicySyncStatus) -> str:
    return value


def deserialize_cbor(data: str) -> EnforcedPolicySyncStatus:
    return cast(EnforcedPolicySyncStatus, data)
