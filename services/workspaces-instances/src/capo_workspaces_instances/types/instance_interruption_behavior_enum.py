"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#InstanceInterruptionBehaviorEnum``."""

from typing import Literal, TypeAlias

InstanceInterruptionBehaviorEnum: TypeAlias = Literal[
    "hibernate",
    "stop",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceInterruptionBehaviorEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceInterruptionBehaviorEnum) -> str:
    return value
