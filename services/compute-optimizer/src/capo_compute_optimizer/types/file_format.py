"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#FileFormat``."""

from typing import Literal, TypeAlias

FileFormat: TypeAlias = Literal["Csv",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FileFormat) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FileFormat) -> str:
    return value
