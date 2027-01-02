"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CpuCreditsEnum``."""

from typing import Literal, TypeAlias

CpuCreditsEnum: TypeAlias = Literal[
    "standard",
    "unlimited",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CpuCreditsEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CpuCreditsEnum) -> str:
    return value
