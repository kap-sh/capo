"""Generated from Smithy shape ``com.amazonaws.applicationinsights#UpdateStatus``."""

from typing import Literal, TypeAlias

UpdateStatus: TypeAlias = Literal["RESOLVED",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateStatus) -> str:
    return value
