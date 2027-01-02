"""Generated from Smithy shape ``com.amazonaws.memorydb#InputAuthenticationType``."""

from typing import Literal, TypeAlias

InputAuthenticationType: TypeAlias = Literal[
    "password",
    "iam",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputAuthenticationType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InputAuthenticationType) -> str:
    return value
