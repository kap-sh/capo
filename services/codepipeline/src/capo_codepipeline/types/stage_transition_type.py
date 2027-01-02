"""Generated from Smithy shape ``com.amazonaws.codepipeline#StageTransitionType``."""

from typing import Literal, TypeAlias

StageTransitionType: TypeAlias = Literal[
    "Inbound",
    "Outbound",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StageTransitionType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StageTransitionType) -> str:
    return value
