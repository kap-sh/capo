"""Generated from Smithy shape ``com.amazonaws.directoryservice#TargetType``."""

from typing import Literal, TypeAlias

TargetType: TypeAlias = Literal["ACCOUNT",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetType) -> str:
    return value
