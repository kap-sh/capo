"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#AutoRecoveryEnum``."""

from typing import Literal, TypeAlias

AutoRecoveryEnum: TypeAlias = Literal[
    "disabled",
    "default",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AutoRecoveryEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AutoRecoveryEnum) -> str:
    return value
