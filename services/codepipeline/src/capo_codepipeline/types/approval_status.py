"""Generated from Smithy shape ``com.amazonaws.codepipeline#ApprovalStatus``."""

from typing import Literal, TypeAlias

ApprovalStatus: TypeAlias = Literal[
    "Approved",
    "Rejected",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApprovalStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApprovalStatus) -> str:
    return value
