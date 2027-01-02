"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#AmdSevSnpEnum``."""

from typing import Literal, TypeAlias

AmdSevSnpEnum: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AmdSevSnpEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AmdSevSnpEnum) -> str:
    return value
